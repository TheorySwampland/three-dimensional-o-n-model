# 两个内点的完整探针界

沿用[两个复高斯探针](two-probe.md)的记号，设 $V=S\sqcup\{a,b\}$，$X=\xi_a,\ Y=\xi_b$。若 $|S|\le 2$，则任意实对称、半正定、逐项非负的协方差 $C$ 及任意复内场都满足该文的 (2)–(4)。证明给出一般点数的一个奇异值充分条件。

## 两次降阶

设
$$
  p=\prod_{i\in S}(\xi_i+h_i),\quad
  p_A=\prod_{i\in S\setminus A}(\xi_i+h_i),\quad
  d_i=C_{ai},\quad e_i=C_{bi},\qquad
  D_d=\sum_{i\in S}d_i\partial_{\xi_i},\quad
  D_e=\sum_{i\in S}e_i\partial_{\xi_i}.
$$
范数按复高斯 $L^2$ 计算。先取 $C$ 正定。对 $x,y\in\mathbb C$ 写
$$
 N(x,y)=\big|
   \|p\|\|(X+x)(Y+y)p\|-\|(X+x)p\|\|(Y+y)p\|
              \big|.
$$
只需对所有 $x,y$ 证明 $N(x,y)\le K$。确实，固定 $x$ 再对 $y$ 取上确界，恰得到[两探针位移式 (5)](two-probe.md#三种写法)的平方根。具体地，将 $Y$ 在两个概率律中的复均值及标准差分别记为 $(m,r),(m',r')$。两个二阶根矩之差的绝对值为这两点到 $(-y,0)$ 的距离之差的绝对值，上确界就是两点距离。若标准差不同，取过两点的直线与高度零平面的交点即可。若标准差相同，让 $-y$ 沿均值差方向趋于无穷。

置 $q=(\bar x+D_d)p$。全纯高斯空间上，乘以 $X+x$ 的伴随在内点多项式上为 $\bar x+D_d$，以及
$$
 \|(X+x)p\|^2=\|q\|^2+C_{aa}\|p\|^2,\qquad
 \|(X+x)(Y+y)p\|^2
  =\|(Y+y)q+C_{ab}p\|^2+C_{aa}\|(Y+y)p\|^2.
$$
这些等式由高斯分部积分与一次对易得到。因此 $N$ 中两根号下有共同的非负加项 $C_{aa}\|p\|^2\|(Y+y)p\|^2$，去掉后只会增大绝对差。再用范数三角不等式剥去 $C_{ab}p$，继而对乘以 $Y+y$ 同理降阶，得到
$$
 N(x,y)\le C_{ab}\|p\|^2+
          \big|\|p\|\|(\bar y+D_e)q\|-\|q\|\|(\bar y+D_e)p\|\big|.       \tag{1}
$$

## 一个对称张量

在包含所需多项式的有限维复 Hilbert 空间中取正交规范基，将 $f\otimes g$ 看成系数矩阵 $f g^{\mathsf T}$，不作共轭。换规范基是左右酉变换，不改变奇异值。写 $\sigma_j$ 为降序排列的奇异值，$\|\cdot\|_*$ 为其和，置
$$
          \chi(L)=\sigma_1(L)+\sigma_2(L)-\sum_{j\ge3}\sigma_j(L).
$$
用到两条基本界
$$
 \begin{aligned}
 \chi(L+R)&\le\chi(L)+\|R\|_*,\\
 \big|\|A\|_*-\|B\|_*\big|&\le\chi(A-B)
                 \qquad (\operatorname{rank} A,\operatorname{rank} B\le2).
 \end{aligned}                                                       \tag{2}
$$
事实上 $\sum_j|\sigma_j(A)-\sigma_j(B)|\le\|A-B\|_*$。可先对 Hermitian 矩阵的有序特征值证明，将差按谱分解逐次加有符号的秩一矩阵。每步所有特征值同向变化，变化量的绝对值之和正是该步矩阵的迹范数。对非 Hermitian 矩阵改用非对角块为 $A,A^*$、对角块为零的 Hermitian 扩张，其特征值为正负奇异值。这就给出第一条界。若 $A$ 秩至多二，将 $A$ 与 $A-B$ 比较，有
$$
   \|B\|_*\ge \sum_j|\sigma_j(A)-\sigma_j(A-B)|
                   \ge \|A\|_*-\chi(A-B).
$$
交换 $A,B$ 得第二条界。

又有 $\|f\otimes g+g\otimes f\|_*=2\|f\|\|g\|$。若 $f\ne0$，以 $f/\|f\|$ 为首个基向量，$g$ 在头两坐标为 $\alpha,\beta$，则两个奇异值的平方和为 $\|f\|^2(4|\alpha|^2+2|\beta|^2)$，乘积为 $\|f\|^2|\beta|^2$，即得。

考虑
$$
 \mathcal L=
 p\otimes D_d D_e p+D_d D_e p\otimes p
          -D_d p\otimes D_e p-D_e p\otimes D_d p .
$$
将 $D_d,D_e$ 分别替换为 $\bar x+D_d,\bar y+D_e$，张量不变。于是用替换后的两对秩至多二的矩阵，(2) 给出
$$
       N(x,y)\le C_{ab}\|p\|^2+\tfrac12\chi(\mathcal L).                \tag{3}
$$

## 按两端展开

以 $\xi,\eta$ 表示张量的两个变量，对 $i\ne j$ 定义
$$
        U_{ij}(\xi,\eta)=(\xi_i-\eta_i)(\xi_j-\eta_j)
                             p_{\{i,j\}}(\xi)p_{\{i,j\}}(\eta).
$$
直接展开可得
$$
 \mathcal L=-2\sum_i d_i e_i\,p_{\{i\}}\otimes p_{\{i\}}
                  +\sum_{i<j}(d_i e_j+d_j e_i)\,U_{ij}.
$$
在 $S$ 内记
$$
              K_{ij}=\sum_{\gamma:i\to j}C_\gamma\,\|p_{V(\gamma)}\|^2,
$$
其中取不重复顶点的路，删集 $V(\gamma)$ 包含两端，当 $i=j$ 只取长度零的路。则 $K=C_{ab}\|p\|^2+\sum_{i,j} d_i e_j K_{ij}$。由 (2) 第一式，先按迹范数处理对角项，故一般点数的充分条件是
$$
 \boxed{\qquad
 \chi\!\left(\sum_{i<j}(d_i e_j+d_j e_i) U_{ij}\right)
                 \le 2 \sum_{i<j}(d_i e_j+d_j e_i) K_{ij}.
 \qquad}                                                            \tag{4}
$$
这里 $\chi$ 在秩大于四时可能为负，(3) 中的完整张量则秩至多四。不需要也不能直接假定 $\chi$ 次可加。

若 $|S|<2$，(4) 两边都为零。若 $S=\{i,j\}$，写
$$
              u=C_{ii},\qquad v=C_{jj},\qquad c=C_{ij}.
$$
有 $K_{ij}=c$。$U_{ij}$ 在一次齐次多项式空间上的块为
$-\xi_i\otimes \xi_j-\xi_j\otimes\xi_i$，奇异值为 $\sqrt{uv}+c,\sqrt{uv}-c$。这是因为两向量的内积是实数 $c$，在实规范基中直接对角化即可。常数及二次齐次多项式上的另一块为
$\xi_i\xi_j\otimes 1+1\otimes \xi_i\xi_j$，奇异值均为
$\|\xi_i\xi_j\|=\sqrt{uv+c^2}$。两块所用的子空间由共同相位对称正交。因此
$$
              \chi(U_{ij})=2c .
$$
这正好给出 (4)，故证得两内点的完整判据。用 $C+\epsilon I$ 传极限即可处理半正定情形。对三个以上内点，(4) 仍需控制多组 $U_{ij}$ 合并时的奇异值。
