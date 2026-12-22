# 无色圈的占用维数、互相奇异和标号厚点

**研究推导，待复核。** 采用[圈上的分段归还](cut.md)的零场、W、可积纪录、牛顿核及 $K-2\alpha^2G^2=0$。取 $N\ge3$。结论对同一份[连续无色圈表](limit.md)上的每个非零编号同时成立。

## 单圈的对数平均

取非负非零光滑 $\psi$ 支在 $1<|z|<2$，$|\psi|\le1$。写
$$
  r_j=4^{-j},\qquad u_{j,x}(z)=r_j^{-2}\psi((z-x)/r_j),\qquad
  V_{n,x}=\sum_{j=1}^n u_{j,x},\qquad
  b=\alpha\int G(z)\psi(z)\,dz .
$$
则几乎处处对每个 $\gamma$ 及 $L_\gamma$ 几乎每个 $x$，
$$
        \lim_{n\to\infty}\frac1n L_\gamma(V_{n,x})=2b,\qquad
        \lim_{r\downarrow0}\frac{\log L_\gamma(B(x,r))}{\log r}=2 .
                                                                    \tag{1}
$$
不同编号的 $L_\gamma$ 两两互相奇异。更具体地，若 $\lambda\ne\gamma$，则
$$
                 L_\lambda(B(x,r))=o(r^2)
                             \quad(L_\gamma\text{ 几乎每个 }x).      \tag{2}
$$

给每圈取[独立连续标号](label.md)，任取固定有界实 Borel 函数 $f$。对应的场 $H_f$ 满足
$$
       \boxed{\qquad
          \lim_{m\to\infty}\frac{H_f(V_{m^2,x})}{m^2}
                      =2b f(U_\gamma)
                                  \quad(L_\gamma\text{ 几乎每个 }x).
                   \qquad}                                          \tag{3}
$$
这可以同时用于可数个 $f,\psi$。例如原有的独立 $N$ 色染色，在某圈的典型点上，该圈颜色的 Wick 平方给出 $2b$，其余各色为零。无色表的和 $H$ 也给 $2b$。若用中心化连续标号场 $Z$，(3) 直接读出 $U_\gamma-1/2$。这里给定的是圈占用典型点，不要求对整份拓扑支撑的每个点成立。

## 按同圈的两枚点取样

取[两点选择](cut.md#对无色表作标记)，按 $\mathbb E\sum_\gamma L_\gamma(dx)L_\gamma(dy)$ 积分。用紧区穷竭。由于[二次密度](limit.md#无色表与独立染色)，没有任何圈含原子，可以只看 $x\ne y$。对几乎每组 $x,y$ 固定条件律，记选中圈为 $\gamma$，两弧占用之和就是 $L_\gamma$。以下所有仅用 $x$ 的几乎处处结论，最后对 $y$ 积分即可得到所需的单圈形式。的确每个非零 $L_\gamma$ 在某个紧区有正质量。

选实窗 $u$，按[分段公式 (2)](cut.md#对无色表作标记)在前两轴同取 $u$，第三轴取 $-2u$。因为
$Q_1^-+Q_2^--2Q_3^-$ 给定未染色的整表和两点以后均值为零，条件 Jensen 给
$$
   \mathbb E\big[e^{L_\gamma(u)}\mid x,y\big]
       \le \mathbb E e^{Q_1(u)+Q_2(u)-2Q_3(u)}
                       \cdot\big(\mathbb E e^{B_{xy}(u)}\big)^2 .
                                                                    \tag{4}
$$
$B_{xy}$ 为归一参考占用。相应一次均值是两倍参考均值。取充分大的固定 $j_0(x,y)$ 使 $r_{j_0}\le |x-y|/8$。于是[端点环带的估计 (1)](../slot/annulus.md#结论)和同样的参考级数证明给出
$$
   \mathbb E\left[\exp\left(\sum_{j=j_0}^n a_j
                  (L_\gamma(u_{j,x})-2b_j)\right)\mid x,y\right]
                              \le\exp\left(C\sum_{j=j_0}^n a_j^2\right)
$$
只要 $\max|a_j|\le c$，其中 $b_j=b+O(r_j/|x-y|)$。对适当的统一正、负参数用指数尾与 Borel–Cantelli 得到 (1) 第一式。单层还给出
$L_\gamma(u_{j,x})=O(\log(2+j))$
几乎处处。为上控球质量，可另取一枚支在 $1<|z|<2$ 的径向 $\psi$，在一个闭子环带有严格正下界，并同时对有限组初始半径作相同的单层估计，使这些环带覆盖去心小球。求和并用无原子性得
$$
         L_\gamma(B(x,r))\le C(x,\gamma)r^2\log(2+|\log r|) .
$$
反向，对任意 $\delta>0$，在 $n\le j\le(1+\delta)n$ 中总有一层使 $L_\gamma(u_{j,x})\ge b$，只须将两个初始和相减。于是半径 $2r_n$ 内的质量至少为 $b r_n^{2+2\delta}$。再送 $\delta\downarrow0$ 得局部维数。

## 异圈和连续标号

对 (2)，在[无色局部平方 (1)](square.md)中取 $v\ge0$，在固定紧区的邻域为一。对任意两枚不同圈及 $r=4^{-j}$，$B_r(L_\gamma,L_\lambda)$ 的二阶范数至多为 $C_v\sqrt r$。在紧区 $K$，由 $\eta$ 在零点附近严格正，有
$$
       \int_K r^{-2}L_\lambda(B(x,c r))\,L_\gamma(dx)
                                  \le C B_r(L_\gamma,L_\lambda).
$$
右边期望逐层可和。由 Fubini、单调性和紧区穷竭得到 (2)。而由 (1) 第一式，每圈自身在典型点的上二次密度严格正，于是不同圈互相奇异。

对 (3)，仍在两点选择下。先取 $f=1$。由[无色和的分布平移 (3)](cut.md#对无色表作标记)，$H$ 在这种选择下为原律加两份独立参考桥占用。原律 $H_0(V_{n,x})$ 的二阶矩为 $O(n)$，由 $G^2$ 的环带估计即得；两个参考桥各自的对数平均为 $b$。因此 $H(V_{m^2,x})/m^2\to 2b$ 几乎处处。

再估未选圈的贡献。由[未用的第三轴](cut.md#对无色表作标记)，给定位置时 $Q_3^-$ 仍有原轴 $Q_3$ 的律。给定全表及所选编号，以各未选圈的独立颜色计算条件方差，得
$$
       \frac1N\left(1-\frac1N\right)
       \mathbb E\left[\sum_{\lambda\ne\gamma}
                    L_\lambda(V_{n,x})^2\ \middle|\ x,y\right]
                         \le \mathbb E Q_3(V_{n,x})^2\le C n .
$$
所以在 (3) 中，除去 $\bar f H$ 和选中圈的中心化项，其余各圈独立中心标号和的二阶矩至多是 $C_f n$。沿 $n=m^2$ 归一后几乎处处趋零。选中圈的时间用 (1) 即得 (3)。
