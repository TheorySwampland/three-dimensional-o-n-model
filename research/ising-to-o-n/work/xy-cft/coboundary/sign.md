# 非遍历平均中只须控制一枚远腿剪切的负部

**条件定理，研究推导待复核。** 沿用[通量磁腿](wrench.md)的三维自由 XY 假设。共同二点为 $\delta_{ab}|x-y|^{-q}$，$1<q=2\Delta<2$，无接触。只在平均四点上假设共形及应力系数 $B>0$。不假定各样本分别伸缩不变，也不要求样本律在倍率二下不变。

取 $p=e_1$ 及 $0<s<1/4$，用
$$
      W_s=\frac{(2s)^{q-3}}{2}
       \big(\Phi(p+s e_1)\cdot\Phi(p-s e_1)
                    -\Phi(p+s e_2)\cdot\Phi(p-s e_2)\big).
$$
第一对径向，第二对切向。固定任一单位方向 $\omega$，记
$$
             L_s(P)=\frac1B\lim_{R\to\infty}R^q
               \langle\Phi^1(R\omega)\Phi^1(0) W_s\rangle_P .
                                                                   \tag{1}
$$
对每个固定 $s$，由[奇磁词的远腿首项](../stress/fusion.md#对非高斯复返场的结论)存在，与方向无关。只用原四点，不含通量或六点。

若
$$
                \boxed{\quad\liminf_{s\downarrow0}
                          \int (L_s(P))_-\,d\nu(P)=0,\quad}         \tag{2}
$$
则 $\nu$ 对一族**非高斯、带非零格点应力的共形磁场**赋正概率。若仅另假设下文定义的一次系数 $\lambda(P)$ 有严格正的一致下界，同一结论成立且几乎每份样本都如此。这两项尚未无条件证出。这里代替了[荷二及剪切的谱条件](../mixture.md)，并未由平均非负推出逐份非负。

## 两个读数

在反射平面上取正侧点与其像间距为一。令 $\Phi,\Psi$ 为普通第一实分量和[通量第一分量](wrench.md#带权通量式和二点)在此点的反射向量。令
$$
            \lambda(P)=\langle\Psi,\Phi\rangle_P,\qquad
                   \mu(P)=\|\Psi\|_P^2 .
$$
$\Phi$ 的逐份范数为一。由直积分 Cauchy 和公共空间的正交性，
$$
              \mu\ge\lambda^2,\qquad
               \lambda\in L^2(\nu),\quad\mu\in L^1(\nu),\qquad
                           \int\lambda\,d\nu=1 .                    \tag{3}
$$
下文证明
$$
           \boxed{\quad \int L_s\,d\nu\longrightarrow1,\qquad
                       \lambda L_s\longrightarrow\mu
                                      \quad\text{于 }L^1(\nu).\quad} \tag{4}
$$
这里第二式是带有符号的 $\lambda$，没有先在样本内除以它。

## 混合四点的远腿

取任意有界实样本权 $h$。由[一枚通量腿的位置无关](wrench.md#取值与共形)，
$$
                \langle\Psi^1(x)\Phi^1(0)W_s\rangle_h
$$
所用的每个混合四点都按共同维数共形。先对固定 $s$ 将 $x=R\omega$ 送远。有
$$
   \lim_{R\to\infty}\frac{R^q}B
      \langle\Psi^1(R\omega)\Phi^1(0)W_s\rangle_h
                           =\int h(P)\lambda(P) L_s(P)\,d\nu(P).     \tag{5}
$$
确实在过 $R\omega/2$ 的中垂面上，对三个固定内磁点词 $F$ 逐份扣去 $\sum_j\gamma_P^j(F)\Phi^j(0)$，其中
$\gamma_P^j(F)=\lim_{r\to\infty} r^q\langle\Phi^j(r\omega) F\rangle_P$。扣除后反射范数为 $o(R^{-\Delta})$，理由同[奇端首项消去](../mirror/scalar.md#在无穷远的首项为零)。带权平方范数逐份有共同上界，来自奇端配对至少含一条长边。故在直积分中仍有该小量。远端 $\Psi$ 的直积分范数为 $O(R^{-\Delta})$，对每一份乘磁点的逐样本系数则可用[带权二点 (3)](wrench.md#带权通量式和二点)，所以得到 (5)。这里只在固定 $s$ 取远腿极限。

## 一枚剪切的三点

记 $W$ 为[未作 Ward 定标的应力](../stress/diagonal.md#不用紧谱的分离极限)，$T=-3\Delta W/(8\pi B)$。由混合四点的共形律，三点
$$
        U_{ij,h}(z;x,y)=
                \langle\Psi^1(x)\Phi^1(y) W_{ij}(z)\rangle_h
$$
是标量、标量、维数三无迹二张量的共形三点。这里先取 $x,y,z$ 不共线。在有限宽度中把剪切放在普通的两枚磁点上，所得四点是已证明的混合共形核。选一条时间方向使 $x,y,z$ 严格依次排列。两腿剪切作为最远端在平均四点的径向空间强收敛，嵌入相应半空间。中间一枚磁点的[热夹](../modular/local.md#两端留白)逐份有共同算子界，另一端 $\Psi$ 在直积分中有界。这就得到极限。若先作局部 Möbius 换元，变换后在剪切小球内的模板仍由[两腿径向初级律](../mirror/six.md#应力向量与一腿乘积)给同一极限乘旋转及三次倍率。因此 $U$ 具有所述变换律。三个互异点中可严格分隔 $x$ 时，可用[合成向量](../mirror/four.md#反射平方恰好共面)与 $x$ 配对，得到包括共线位置的解析延拓。

在 $y=0$，把 $x$ 按其标量权放到无穷远。由旋转和伸缩，其值必为
$$
       U_{ij,h}(z;\infty,0)
               = b_h |z|^{-3}
                     \left(\frac{z_i z_j}{|z|^2}-\frac{\delta_{ij}}3\right).
                                                                    \tag{6}
$$
具体地，先选一个反演中心 $c$ 不在 $0,e_1,e_2$ 的平面上。$R\omega$ 变到趋于 $c$ 的点，另外三枚按普通反演处理。在固定 $s$ 时先取 $R\to\infty$，得到有限位置的混合四点；再取 $s\to0$，得到上段的剪切三点。这同时说明 (5) 左端随后取 $s\to0$ 得 $b_h/B$，因为 $z=e_1$ 处与 $e_1e_1^t-e_2e_2^t$ 收缩给一。此收敛对 $\|h\|_\infty\le1$ 一致。变换后待取极限的只是端部两腿剪切在公共空间的强收敛，乘 $h$ 不改变 Cauchy 的上界。不同方向所用的反演中心可依位置选择。

通量定义给出，在固定 $x\ne y$ 时，
$$
   \langle\Psi^1(x)\Psi^1(y)\rangle_h
    =\frac{3}{8\pi B}\int_{|z-y|=r}
                  n_i(z-y)_j U_{ij,h}(z;x,y)\,dS_z,\qquad
                            0<r<|x-y|/2 .                           \tag{7}
$$
由 $U$ 的伸缩律，右侧齐次次数为 $-q$。取 $y=0$，$r=1$，再将 $x$ 送往无穷。极限在球面上一致，由 (6) 作有限位置的共形换元即可。确实有限位置也可先将 $x$ 反演到无穷，再平移 $y$ 至零；球面在所有充分大 $|x|$ 时离两点有共同余量。收缩积分为 $8\pi b_h/3$，故
$$
           \langle\Psi^1(x)\Psi^1(y)\rangle_h
                 =(b_h/B)|x-y|^{-q},\qquad
                           b_h/B=\int h\mu\,d\nu .
$$
结合 (5) 及对所有 $\|h\|_\infty\le1$ 的一致收敛给 (4) 的第二式。第一式将 (5) 的远腿改成普通磁腿且取 $h=1$，使用已知平均四点共形；(6) 此时系数为 $B$，见[两腿初级系数 (4)](../stress/diagonal.md#不用紧谱的分离极限)。

## 只剩负部

沿实现 (2) 的序列再取子列，使 $\lambda L_s\to\mu$ 及 $(L_s)_-\to0$ 几乎处处。$\lambda<0$ 将使 $\mu\le0$，与 (3) 冲突。在 $\lambda=0$ 上必有 $\mu=0$。在 $\lambda>0$ 上，$L_s\to\mu/\lambda$。由 Fatou 及 (4)，
$$
        1\ge\int_{\{\lambda>0\}}\frac{\mu}{\lambda}\,d\nu
                \ge \int\lambda\,d\nu=1 .
$$
故 $\mu=\lambda^2$ 几乎处处。另一版本若 $\lambda\ge c>0$，则直接将 (4) 的第二式除以 $\lambda$ 取积分得到同样结论。

于是 $\Psi=\lambda\Phi$ 是反射向量等式。在任意平面和高度均成立，因为 (3)、(7) 及带权二点式给出逐份相同的范数等号。位置导数也相同，普通磁腿的导数范数逐份由共同二点决定。按[只对有响应的样本取结论](../mixture.md#只对有响应的样本取结论)，$\lambda>0$ 的样本几乎处处全阶共形，且其自身的四点系数为 $B_P=B\lambda(P)>0$。这一部分由 (3) 有正概率。
