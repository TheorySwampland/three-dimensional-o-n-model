# 单轴极限在正交不变柱函数上的变差

沿用[不同轴的投影公式](tensor.md)的 $\mathcal M,L_X,\nu_i,m$ 及有序事件 $\mathcal A$。假设
$$
                        p=\nu_i(\mathcal A)/m>0 .
$$
在[局部折叠交比](palm.md#一个必须有正质量的分支)有正下极限子列且存在非参考极端态的情形，必能得到这个条件。以下性质仅对**带一枚根标号的线性泛函**断言。

取任意 $q\ge1$ 以及任意内半径 $R$，可在 $Q_R$ 外选取 $2q$ 个相互分离的有限环域，支撑一个满足 $|W|\le1$ 的连续实自旋柱函数。可要求 $W$ 在全局 $O(2)$ 下不变，并在任意单点 $s_j\mapsto-s_j$ 下不变。仍有
$$
 \boxed{\quad
            L_X(X_i W)\ \ge\ \frac{mp}{4}\left(\frac{\pi}{2}\right)^{2q}.
 \quad}                                                              \tag{1}
$$
相邻所选环域半径间的倍率下界可以预先任意指定。环域宽度没有一致上界。特别地，即使只在共同正交不变的方向直线记录上，根读数的变差也不可能在远处有限窗上一致有界。

## 取二次谐波

令 $F_n$ 为[有序分支检测](tensor.md#有序分支检测的迭代极限)中的连续近似，取值于 $[0,1]$。记 $v_\alpha=(\cos\alpha,\sin\alpha)$，取
$$
 D_n(\alpha)=F_n(t^{v_\alpha})-F_n(1-t^{v_\alpha}),\qquad
 Z_n=\int_0^{2\pi} e^{2\mathrm i\alpha}D_n(\alpha)\frac{d\alpha}{2\pi}.
$$
$D_n$ 实且模长不超过一。沿 $Z_n$ 的方向取实部得
$$
               |Z_n|\le\int_0^{2\pi}|\cos(2\alpha)|
                                      \frac{d\alpha}{2\pi}=\frac2\pi . \tag{2}
$$
各点的符号任意改变都不影响 $Z_n$，全部自旋转动 $\phi$ 使其乘 $e^{2\mathrm i\phi}$，关于 $X$ 轴反射使其共轭。

将 $\mathcal M$ 复线性延伸。按投影公式，固定一批，条件矩阵为
$$
       d_n(S)(2P_{v_\alpha}-I),\qquad
       d_n(S)=\mathbb E[F_n(t)-F_n(1-t)\mid S]\longrightarrow a(S)
                            \quad\text{于 }L^1,
$$
其中 $a(S)$ 是有序分支指标。故 $Z_n,\bar Z_n$ 对应的极限矩阵分别为 $a(S)B,a(S)\bar B$，其中
$$
 B=\int_0^{2\pi}e^{2\mathrm i\alpha}(2P_{v_\alpha}-I)
            \frac{d\alpha}{2\pi}
       =\tfrac12\begin{pmatrix}1&\mathrm i\\ \mathrm i&-1\end{pmatrix}.
$$
相邻批次作用次序不能颠倒。对固定 $l$ 和符号表 $\epsilon_j=\pm1$，设 $Z^{(+)}=Z,\ Z^{(-)}=\bar Z$，$B$ 记号同理。于是
$$
 \lim_{n_1\to\infty}\cdots\lim_{n_l\to\infty}
        \mathcal M\left(\prod_{j=1}^l Z_{n_j}^{(\epsilon_j)}\right)
       =p B^{(\epsilon_l)}\cdots B^{(\epsilon_1)} .                   \tag{3}
$$
确实对固定各个窗可按一致范数积分，因为根泛函在固定窗上连续。逐步移走最外一批时，[跨批上界 (6)](tensor.md#跨批段的统一上界)对标记的各个轴及最外批的大小一致。故可在角积分内执行同样的好坏事件分拆，先在好事件上积分矩阵，再逐批用 $d_n\to a$。等价地，用有限个等距角作离散平均先得有限和式，连续角的这个论证避免任何随窗增大的求积误差。

由于 $B^2=0$、$\bar B B$ 为秩一正交投影，且实部为 $I/2$，(3) 中符号不交替时极限为零。取 $l=2q$，按 $+,-,\ldots,+,-$ 交替，并置
$$
        W=\left(\frac{\pi}{2}\right)^{2q}
          \operatorname{Re}\prod_{j=1}^q
                              Z_{n_{2j-1}}\bar Z_{n_{2j}} .
$$
由 (2) 得所需上界和不变性。其 $\mathcal M$ 的迭代极限为 $p(\pi/2)^{2q} I/2$。从最内一批起顺次选窗，每次都可要求避开此前选定的任意大盒，最终在 $XX$ 元保留极限的一半，得 (1)。

## 两个后果

第一，(1) 中可以改为**非负**柱函数，要求读数为任意大的负数。只要取 $(1-W)/2$ 并用 $L_X(X_i)=m$。因此要用正性排除 $p>0$，仅需证明这族函数上的统一下界。单轴函数 $F(t)$ 的非负性不足以给出它。

第二，记 $\mathcal D_A$ 为有限集 $A$ 上各自旋所在的无向直线。用[奇读数极限](palm.md#奇读数的旋转)中取极限前的律 $\Lambda_n$ 及分母 $m_n$，对 (1) 选定的窗并集 $A$，有
$$
     \liminf_n \frac1{m_n}
      \mathbb E_{\Lambda_n}\left|
            \mathbb E_{\Lambda_n}(X_i\mid\mathcal D_A)\right|
                  \ \ge\ \frac{mp}{4}(\pi/2)^{2q}.                    \tag{4}
$$
这是因为 $W$ 对 $\mathcal D_A$ 可测，而 $X_i W$ 已是对 $X$ 反号奇、对 $Y$ 反号偶的测试。此处沿定义根泛函的同一列取极限。甚至可以把 $\mathcal D_A$ 换成这些直线在共同正交群下的轨道。由此可见，若能对该族联合记录证明一次绝对矩的 $O(m_n)$ 界，就能排除有序分支。由有界性直接得到的无尺度界仍允许 (4)。
