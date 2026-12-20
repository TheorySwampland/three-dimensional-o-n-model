# 齐次中间场下的单样本层判据

取三维最近邻铁磁球面模型，$N\ge5$，固定 $\beta>0$，假设 $m_*=0$。考虑横截面积 $A$ 的自由柱，两原端面 $S,V$ 相距 $n$，横截面各边与 $n$ 同阶，两端外可各自选择有无长度 $p$ 的自由延伸。沿用[端场和守恒流](flow.md)。这里的必要条件只用**一张实际图和一对实际端场**，中间段竖直转移也完全相同。不对端场取平均。最后会用端场积分选出这样的样本。

写 $D=A/n$，$B$ 是从 $\lceil n/3\rceil$ 到 $\lfloor2n/3\rfloor$ 的全部横层，$r$ 为其层数。给定 $L=t\mathbf1_S,R=s\mathbf1_V$，在 $B$ 内加常数轴场 $w$，总场为 $H=L+R+w\mathbf1_B$。令
$$
 K_{ij}=\langle Y_iY_j\rangle,\qquad m=KH,\quad u=KL,\quad v=KR,
 \quad \gamma=L^{\mathsf T}KR .
$$
用 $k$ 为层编号，记
$$
 U_k=\sum_{i:\,k(i)=k}u_i,\qquad
 V_k=\sum_{i:\,k(i)=k}v_i,\qquad Z_k=U_k+V_k.
$$
这里 $Z_k$ 只表示层响应，不是配分函数。

## 齐次场的代价

存在任意慢增大的 $b_n\to\infty$，使齐次场
$$
                         w_n=\frac{b_n\log(2n)}{n^2}                 \tag{1}
$$
在全部四图的**零端场**下只付 $o(D\log n)$ 的对数配分代价，一致于 $p$。更精确地，在这些图及 $0\le w\le1/n$ 上令
$$
        \epsilon_n=\sup \frac1{|B|}\sum_{i\in B}
                            \langle X_i\rangle_{0,0,w}.
$$
则 $\epsilon_n\to0$。在 $B$ 中均匀选根，任何固定邻域内场趋零，且渐近看不见边界。任意极限都是平移不变零场 Gibbs 态，故磁化为零。可取
$b_n=\min(\epsilon_n^{-1/2},\log(2n))$ 或任意趋无穷的更小量。压强凸性把每张图的代价上界为
$w_n |B|\epsilon_n=o(D\log n)$。

由[四图端场积分](obstacle.md#障碍场的存在和总压强代价)，对原零场自由柱的对数交比 $C_{n,p}$ 有
$$
 C_{n,p}\le o(D\log n)+C_{N,\beta}\log^2(2n)\,\overline\gamma .
$$
上横线仅在此处使用，表示四图和对数端场的平均。强场锁定代价 $O(D)$ 已归入小量。

## 两个确定性条件

若普通居中自由柱有沿柱方向不平移不变的聚点，则沿一列 $n$ 及任意充分大的相应延伸长度，必有一张图及一对 $n^{-2}\le t,s\le(1+\beta)n^2$，满足
$$
                  cD/\log(2n)\le\gamma\le C_\beta D.                 \tag{2}
$$
这由[半步采样的临界常数](sampling.md#临界常数)及[延伸交比](../center.md#两面加场和自由端的交比)从 $C_{n,p}\ge c'D\log(2n)$ 选出。

对于**每个**满足 (2) 的样本，都有
$$
 \boxed{\qquad
   \sum_{k\in B} Z_k\le C_\beta D/w_n
                \le C_\beta\frac{An}{b_n\log(2n)},\qquad
   \frac{\sum_{k\in B} Z_k}{n^2\gamma}\longrightarrow0 .
 \qquad}                                                             \tag{3}
$$
原因是三组源 $L,R,w_n\mathbf1_B$ 任意两组之间的总传输逐样本至多为 $C_\beta D$，由[角速度插值](obstacle.md#同一个内场用于全部端场)可见。将 $w_n\mathbf1_B$ 对应的两个估计相加，使用 (1) 和 (2) 即得。这里不用磁化在有端场的情况下趋于零。

因此，对任何在 $B$ 内长度至少 $\epsilon n$ 的连续子段 $I$，$\epsilon>0$ 固定，
$$
    \boxed{\qquad
        \sum_{k,k+1\in I}\frac{A\gamma}{Z_k Z_{k+1}}
                \ge c_{\beta,\epsilon} b_n^2\log(2n).
    \qquad}                                                          \tag{4}
$$
其中常数还可依赖 (2) 的下界常数。各 $Z_k$ 严格正，因原图连通且两端场正。用 $1/(Z_kZ_{k+1})\ge4/(Z_k+Z_{k+1})^2$，再对逐层和用 Jensen，即得下界
$A\gamma (|I|-1)^3/(\sum_{k\in I} Z_k)^2$，由 (3) 推出 (4)。甚至除 $O(n/\sqrt{b_n})$ 层外，有
$$
               \frac{A\gamma}{Z_k Z_{k+1}}
                         \ge c_\beta \frac{b_n\log(2n)}n ,
$$
因为 (3) 使超过 $A/(\sqrt{b_n}\log(2n))$ 的 $Z_k$ 最多出现在所述层数上。

这样，若能在所有 (2) 样本上证明 $\sum_B Z_k\ge c n^2\gamma$，或在某个具固定长度比例的子段上证明 (4) 左边为 $O(\log n)$，则必有中心平移不变性。两个检验中都不需要指数衰减。特别不必对传输指数小的链要求同样的界。

## 一维带符号误差

令 $I$ 如上，$a_k$ 为任意实数，$\max_I a-\min_I a\le C\log(2n)$。由望远镜和 (4)，
$$
 \sum_{k,k+1\in I}
   \frac{A}{Z_k Z_{k+1}}
   \left[\gamma-\frac{Z_k Z_{k+1}}A(a_k-a_{k+1})\right]_+
         \ge (c_{\beta,\epsilon}b_n^2-C)\log(2n).
$$
例如可用 $a_k=\beta U_k/Z_k$，此时扣掉的是
$\beta(U_k V_{k+1}-U_{k+1}V_k)/A$。这只比较整层的量，局部流不要求沿着同一个方向。在换回点态能量时需要注意，(3) 只给一阶和，因而不能从中直接推出[平均流判据](mass.md#零磁化时的平均流能量)中逐点平方和的单样本版本。

## 开迹的长度限制

对 (2) 中每张实际图，按实坐标展开边和场，读出连接 $L$ 与 $R$ 两枚横向标号的开迹，把总权除以 $\gamma$ 作为概率。令 $\ell_B$ 为它经过 $B$ 内边的总次数，重访重复计数。则
$$
       r-1\le\mathbb E_{\rm 迹}\ell_B
                  \le C_{N,\beta}\frac{D}{w_n\gamma}
                  \le C'\frac{n^2}{b_n}.                              \tag{5}
$$
特别是该列实际开迹在中间段的平均长度严格小于扩散尺度的阶。

事实上，每经过一次指定的有向内边 $ij$ 就删去其相应副本，留下 $L,i$ 和 $j,R$ 两对连接。反之切开的两条迹接入新副本即可恢复标记过边的迹。两端点的总次数不变，边重数的阶乘与副本选择消去，见[四腿切面](../../continuity/cut.md#切面)。故有向经过次数的未归一均值为
$$
       \beta\langle Y_i Z_j(L\cdot Y)(R\cdot Z)\rangle ,
$$
其中 $Z$ 表示第二个横向自旋分量。两种横色强迫上述连接，纵场只使用 $X$。把两个方向相加，[横向二阶支配](flow.md#二阶支配)给出的上界是 $\beta z_i z_j$，此处使用 (2) 的非负展开而非只控制净流。因 $0\le z_i\le m_i\le1$，对 $B$ 内边求和至多为 $3\beta\sum_B z_i$。用 (3) 即得。下界是每条迹都要经过全部截面。

所以另一条充分条件是，在 (2) 的单图范围证明
$$
       \gamma\,\mathbb E_{\rm 迹}\ell_B
                  \ge c\frac{A n}{\log(2n)} .
$$
例如在这个范围只证明 $\mathbb E_{\rm 迹}\ell_B\ge c n^2$ 也够。这里的开迹是按球面配对实际抽得的轨迹，尚未证明这个下界。

## 任意小的二维场剖面

(2)–(4) 还可要求在一整族中间场上发生。取另一个单位轴 $T$，与 $X,Y$ 正交。每点任意指定
$$
      W_i=a_i e_X+c_i e_T,\qquad
      w_n\le a_i\le2w_n,\qquad |c_i|\le a_i
                    \quad (i\in B).
$$
其余点仍无内场。剖面须对四图和全部端场样本相同，但各点的 $c_i$ 可任意变号。可以先按上述范围适当减慢 $b_n$ 的增速，再对所有剖面同时作结论。即同一列异常尺寸上，不论怎样给这些内场，都必存在满足 (2) 的实际样本，而且每个这样的样本都有 (3)、(4)。

证明时在零端场下先允许 $0\le a_i\le1/n$ 和 $|c_i|\le a_i$。用 $X,Y$ 和 $T,Y$ 两次整体旋转，得
$$
             m_i^X=(Ka)_i,\qquad m_i^T=(Kc)_i ,
             \qquad |m_i^T|\le m_i^X .
$$
逐项 $K\ge0$ 由横向符号条件给出。故零端场的增压由凸性至多为 $2\sum_B a_i m_i^X$。如第一节在 $B$ 均匀选根，$|B|^{-1}\sum_B m_i^X$ 在这些图中一致趋零。用这个共同上界替换 $\epsilon_n$，再选择 $b_n$ 即得同样的代价。

端场混合导数仍由横核支配，因为场只用了两个方向，见[余维二协方差支配](../lorentz.md#任意分量数的协方差支配)。在 $X,Y$ 面的空间变角保留了所有 $T$ 方向的场项。因而角容量所需的全部证明只需将 $w_n\mathbf1_B$ 换成 $a$，得
$$
                \sum_B w_n z_i\le\sum_B a_i z_i\le C_\beta D .
$$
端场锁定不涉及中间场。按前文同一积分得证。因 $c_i$ 可能变号，这一推广没有使用开迹的非负计数。

## 按局部响应折算的迹长

回到常数内场及 (2) 中的单个实际样本。还可在 (5) 中对每次过边收取**两端各自响应的倒数**。具体地，以 $\mathcal P_B$ 表示开迹在 $B$ 内走过的边表，保留重复，记
$$
          \mathcal L_B=\sum_{ij\in\mathcal P_B}(1/z_i+1/z_j).
$$
则
$$
       \boxed{\quad
           \gamma\mathbb E_{\rm 迹}\mathcal L_B
                     \le 6\beta\sum_{i\in B} z_i
                     \le C_\beta D/w_n ,
      \qquad
          \frac{\mathbb E_{\rm 迹}\mathcal L_B}{n^2}
                      \longrightarrow0 .
       \quad}                                                        \tag{6}
$$
事实上逐边未归一双向均值的上界是 $\beta z_i z_j$。乘该边代价后只剩 $\beta(z_i+z_j)$。这比普通过边计数更敏感，例如在任何 $z_i\le C/n$ 的点集，开迹的到达次数均值至多为 $O_C(n/b_n)$，只计由 $B$ 内边产生的到达。若在 (2) 的范围上能证明 $\mathbb E_{\rm 迹}\mathcal L_B\ge c n^2$，也足以得到精确中心平移性。

还有一个只用实际净流的版本。按[正向子流分解](mass.md#单向偏差与势差)在 $B$ 中保留从首层通往末层的流量 $\gamma$，取其任意路径分解，按流量除以 $\gamma$ 选路径。每条边的保留流仍至多 $\beta z_i z_j$，故满足与 (6) 完全相同的上界。这个推论没有把删除路径中的绕行当作删除原球面配对中的边副本。

(6) 中甚至可以在每个端点分别收取 $1/u_i+1/v_i$。先说明邻点比较。在 $B$ 内相邻的 $i,j$ 有
$$
              c u_j\le u_i\le C u_j,\qquad
              c v_j\le v_i\le C v_j .
$$
确实给定除 $Y$ 外的投影后，符号为零场 Ising，耦合乘两端振幅。按[邻点移动](../../continuity/cut.md#邻点移动)，对任意 $x$ 使用条件符号二点
$T_{xi}\ge T_{xj}T_{ji}$，再用 $T_{ji}\ge |Y_jY_i|\tanh\beta$。给定 $i$ 外的投影，$|Y_xY_j|T_{xj}$ 随 $|Y_i|$ 不减，而 $i$ 的场至多一，条件二次矩有统一正下界。这给 $K_{xi}\ge c K_{xj}$，对相应非负端场求和即可。这个论证不对端点处的强场付费。

由[优化两源比例](flow.md#二阶支配)，开迹经过边 $ij$ 的未归一双向总均值至多为
$$
          \beta(\sqrt{u_i v_j}+\sqrt{u_j v_i})^2
                          \le C_{\beta,N}\min(u_i v_i,u_j v_j).
$$
因此若给每次经过计入两端点，重数保留，得到
$$
 \boxed{\quad
       \mathbb E_{\rm 迹}
            \sum_{ij\in\mathcal P_B}\sum_{x\in\{i,j\}}
                                (1/u_x+1/v_x)
             \le C_{N,\beta}\frac{D}{w_n\gamma}
             \le C'\frac{n^2}{b_n}.
 \quad}                                                             \tag{7}
$$
正向子流仍满足同一上界。这表明两边的横向影响须沿大部分必经横层同时显著。例如固定 $0<d<1$，有 $r-1\asymp n$ 道相邻横层间的切口必须穿过，而过边中某一端 $\min(u_x,v_x)\le b_n^d/n$ 的次数均值为 $O(n/b_n^{1-d})$。没有从守恒流本身得到排除此情形的下界。

## 一个只看两个线性响应的距离

不必抽样开迹。给 $B$ 内每条边 $ij$ 赋确定长度
$$
          d_{ij}=1/u_i+1/u_j+1/v_i+1/v_j ,
$$
以 $d_B$ 记 $B$ 内从首层到末层的最短长度。任一实际开迹都含有这样的子段，故由 (7)
$$
                  \gamma d_B\le C_{N,\beta}D/w_n .
$$
因而异常必使 $d_B=o(n^2)$。这个结论可以抵抗少量的删点。若 $E\subset B$ 满足
$$
                     C_0\sum_{i\in E}u_i v_i\le\gamma/2 ,
$$
其中 $C_0$ 只依赖 $N,\beta$ 且充分大，则删除 $E$ 后的最短长度也至多为 $2C_{N,\beta}D/(w_n\gamma)$。确实，保留的总流量为 $\gamma$ 的正向路径族中，经过 $E$ 的路径质量由这些点相接的 $B$ 内边流量之和控制；这里每条边的流量至多为常数乘邻点响应乘积中较小的一项。于是至少一半流量避开 $E$，用 (7) 对路径长度求平均即可。

这给出一个充分条件。若在每个显著传输的样本上，都能选这样一组 $E$，使删点后 $d_B\ge c n^2$，则中心平移不变。没有在磁化起点证成所需的距离下界。

还可让距离下界随尺寸缓慢变差。用第一节的 $\epsilon_n$，若有 $a_n\ge1$，
$$
       a_n\epsilon_n\to0,\qquad a_n\log(2n)/n\to0,
$$
则充分条件中 $d_B\ge c n^2$ 可降至 $d_B\ge c n^2/a_n$，此时选择 $b_n$ 还须满足 $b_n/a_n\to\infty$。例如令
$$
   b_n=\sqrt{a_n\min(1/\epsilon_n,n/\log(2n))}.
$$
仍有 $w_n\le1/n$ 且 $b_n\epsilon_n\to0$，故代价和显著传输推导不变，$O(n^2/b_n)=o(n^2/a_n)$ 给出矛盾。式 (3) 中的总响应检验与式 (7) 中的平均计长检验也有同样的放宽。
