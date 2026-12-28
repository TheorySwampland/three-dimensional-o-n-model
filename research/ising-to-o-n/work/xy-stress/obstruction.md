# 双镜对称的有限铁磁图可以给出负的混合剪切

**有限图结论，研究推导待复核。** 取两张相交的站镜及[星形探针](star.md)的字符约定。存在零场、自由边界、双镜对称的有限铁磁 XY 图，使同向的
$$
           \boxed{\qquad E[(s_h\cdot D_x)(A_y\cdot D_y)]<0 .\qquad}   \tag{1}
$$
$h$ 是两镜的公共不动点，$x,y$ 是开腔内两条不同的四点轨道。这是两个**完整点积在 Gibbs 权下**的符号。下文不对某个内部分量或某个有号展开项单独定号。

[Ising III 的换路](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/fc38d2fad590a89f2e4e4d115aeaa85914555057/research/stress-tensor-lean/output/StressTensor/Route/Axial.lean#L54)使用双折叠后的逐项正性。在 XY，[局部负矩](../ising-iii/transfer.md#双镜正项法的精确障碍)已经排除同一个分量证明。(1) 还排除了只靠两个镜对称和非负耦合便对任意图给出同向配对非负的结论。它没有确定均匀全格的符号。

## 图

记号 $I$ 表四点轨道。$P$ 只保留 $\sigma$，$Q$ 只保留 $\tau$，$O$ 是两镜的公共不动点。具体地，在一个 $P$ 轨道上，$s_{\sigma\tau}=s_\sigma$，故只剩 $A,B$ 两个字符。在 $Q$ 轨道只剩 $A,C$，在 $O$ 上只剩 $A=s$。同轨道各个**不同**的原格自旋以及不同轨道的自旋都用独立均匀圆周先验。取
$$
 \begin{array}{c|c}
  I& x,y,z\\
  P& p,r,s\\
  Q& q,w\\
  O& h,h_1,h_2
 \end{array}
$$
每条表边 $i j$ 读
$$
 K_{ij}=\tfrac14\sum_{\sigma,\tau}s_{i,\sigma\tau}\cdot s_{j,\sigma\tau}
       =A_i\cdot A_j+B_i\cdot B_j+C_i\cdot C_j+D_i\cdot D_j .
$$
相同的物理边在和中重复时把耦合相加。所有物理边都用普通正点积。三个路径表的每一相邻对放一条表边，
$$
 \begin{array}{c|l|c}
     &\text{路径}&\text{耦合}\\ \hline
  B & x,p,z,r,s,y&d\\
  C & x,q,z,w,y&d\\
  A & h,r,h_1,s,w,h_2,x&t
 \end{array}
$$
同一路径上的名称是要在首项中选出的字符。Gibbs 指数在每条表边上都放完整的 $dK_{ij}$ 或 $tK_{ij}$。第三行中 $s,w$ 的稳定子不同，该边也只有 $A$。前两行总共九条边，第三行六条。

以 $N(d,t)$ 表 (1) 的未归一分子，取 $t\downarrow0$。则
$$
           N(d,t)=d^9\big[-2^{-43}t^6+O(t^8)+O(d)\big] .              \tag{2}
$$
特别取 $d=t^7$ 即得 (1)。

## 强制两条字符路径

把每条表边指数展开。各轨道的先验在其自身的两次镜像置换下分别不变，故积分非零时每个轨道两种镜奇的总次数各自为偶。$D$ 同时携带两种镜奇。两端 $x,y$ 各有一个 $D$ 标记。

沿第一种奇性，所有可能承载它的边只组成第一行的链。沿第二种奇性相应只有第二行。故九条边各至少出现一次，取 $d^9$ 时必须分别用 $B$ 和 $C$。两条链可以共用 $z$，该处对两种奇性仍分别守恒。

再看每个轨道所有自旋同时反号的对称。取出两条链以及四个外标记后，仅 $h,x$ 的次数为奇。所以第三行的六条边都得用奇数次。$d^9t^6$ 的系数即每条表边用一次，全部阶乘为一。有限图上读数有界，二元幂级数绝对收敛，故其余项有 (2) 的余量。

## 八个二值指标

对 $i,j,k,l\in\{1,2\}$ 写
$$
 \begin{aligned}
 T(i,j,k,l)&=\delta_{ij}\delta_{kl}+\delta_{ik}\delta_{jl}
                                       +\delta_{il}\delta_{jk},\\
 R_m(i,j,k,l)&=m\delta_{ij}\delta_{kl}-\delta_{ik}\delta_{jl}
                                       -\delta_{il}\delta_{jk}.
 \end{aligned}
$$
单个均匀圆周自旋的二阶矩为 $\delta/2$，四阶累积量为 $-T/8$。由各自旋独立及字符正交，$I$ 轨道有
$$
 \begin{aligned}
 E_0[D_i A_j B_k C_l]&=-T(i,j,k,l)/512,\\
 E_0[B_i B_j C_k C_l]&=R_7(i,j,k,l)/512,\\
 E_0[(A\cdot D)B_k C_l]&=-\delta_{kl}/128 .
 \end{aligned}
$$
确实不同字符的二阶矩为零，同字符为 $\delta/8$。上两行的四阶累积量均为 $4\cdot4^{-4}(-T/8)$，第三行由第一行收缩。$P$ 轨道有 $E_0[A_i A_j B_k B_l]=R_3(i,j,k,l)/64$ 和 $E_0[B_k B_l]=\delta_{kl}/4$，$Q$ 把 $B$ 换成 $C$。

依次在 $x,y,z$ 使用三份 $I$ 的矩，在 $r,s,w$ 使用三份 $R_3/64$，在 $p,q$ 使用 $\delta/4$，在 $h,h_1,h_2$ 使用 $\delta/2$。两份负号相消，分母是 $2^{50}$。沿 $A$ 链由 $h$ 向 $x$ 依次记指标 $d',i,j,a$，沿 $B$ 链在 $z$ 后记 $u,k,l$，沿 $C$ 链在 $z$ 后记 $v,l$。终点处相等由 $y$ 的 $\delta$ 给出。$x,z$ 的共同指标先求和，有
$$
 \sum_{b,c}T(d',a,b,c)R_7(b,u,c,v)
      =2\delta_{d'a}\delta_{uv}
          +6\delta_{d'u}\delta_{av}+6\delta_{d'v}\delta_{au}.
$$
以 $P_1,P_2,P_3$ 依次记右边三项的 Kronecker 因子。最后的整数和是
$$
 \sum_{d',a,u,v,i,j,k,l}
     R_3(d',i,u,k) R_3(i,j,k,l) R_3(j,a,v,l)
                   (P_1,P_2,P_3)=(80,0,-48).
$$
可用[八指标直接求和](contraction.py)复算。于是分子 $2\cdot80+6\cdot0-6\cdot48=-128$，除以 $2^{50}$ 得 (2)。

## 反例的稳定性

每条表边可各有一份固定正系数。首项只多乘这十五份系数的积。也可把 $h_1$ 换成 $Q$ 轨道，把 $h_2$ 与 $x$ 之间插入一段经 $P$ 的路径。此时要分别检查承载单一奇性的可用边。例如换 $h_1$ 后，两条相邻边因另一端均为 $P$，仍然只允许 $A$，原来的 $\delta/2$ 改为 $\delta/4$。若将 $h_2$ 直接换为 $P$，则 $w,h_2$ 间仍只允许 $A$，$h_2,x$ 间虽允许 $B$，$h_2$ 作为叶端强制该边的 $B$ 次数为偶。于是 $d^9$ 系数中该边可用一次 $A$，有额外偶数次 $B$ 时只进余项。第三行全链仍只用奇数次。这个版本便于在立方格上用不相交的细路实现[同一混合配对的负号](corridor.md)。
