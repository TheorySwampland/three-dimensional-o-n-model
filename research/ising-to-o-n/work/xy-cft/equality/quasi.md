# 角区交换只需单位球上的准解析模

**条件推导，待复核。** 沿用[两个相反能谱](fractional.md#两个相反的能谱)的 $M,\Omega,H$ 和 $X(t)$。以下把[负分数模矩](fractional.md#真空小概率事件的方向)换成一种更弱的小量条件。无需控制一般无界向量的模谱尾，也不需要先有固定正幂。

## 结论

取非减函数 $\ell:[1,\infty)\to[1,\infty)$，要求
$$
         \ell(2+s^4)\le C_\ell\ell(s)\quad(s\ge1),\qquad
              \sum_{n\ge1}\frac{1}{n\ell(n)}=\infty .                \tag{1}
$$
可取 $\ell(s)=\log(e+s)\log\log(e^e+s)$。设 $w$ 为有界算子 $Y$ 的 $Y\Omega$ 或 $Y^*\Omega$。对这两个向量取同一份 $\ell$，要求任意 $m$ 在 $M$ 的**算子范数单位球**中都有
$$
    \|m^*\Omega\|\le e^{-l}
      \quad\Longrightarrow\quad
      |\langle w,m\Omega\rangle|\le C\exp[-c l/\ell(l)]
                                      \qquad (l\ge1).                \tag{2}
$$
只需当 $l$ 足够大时成立。则 $\omega([X(t),Y])$ 在 $I$ 的非空开子段上为零蕴涵在整个 $I$ 上为零。对各测试分别选常数和 $\ell$ 即可。因此[从标量到整个联合读数](fractional.md#从标量到整个联合读数)的结论适用。

若只已知对 $M$ 中正交投影
$$
        \omega(q)\le e^{-l}\quad\Longrightarrow\quad
              \|q w\|\le C\exp[-c l/\ell(l)],                        \tag{3}
$$
则 (2) 也成立。取 $q=\mathbf1_{[e^{-l/2},\infty)}(|m^*|)$，便有 $\omega(q)\le e^{-l}$ 且 $\|(1-q)m\|\le e^{-l/2}$。这不要求将 $Y$ 同时变成同层两个因子的乘积。

## 截断后的两条尾

固定紧子段 $J\subset I$。按[相反能谱的截断构造](fractional.md#两个相反的能谱)取 $\chi_n$，最后使用的固定卷积核取非负、紧支的 Gevrey 二阶概率核。于是
$$
   |\widehat\chi_n(\xi)|\le C
        \exp(-c_0\sqrt{|\xi|})\min(1,(C_0 n/|\xi|)^n).
$$
额外的指数项只需将固定核分部积分至阶数为小常数乘 $\sqrt{|\xi|}$，再用阶乘界。对 $\lambda\in\mathbb R$ 置
$$
       m_n(\lambda)=C_1^{-1}\int
                 e^{-i\lambda t}\chi_n(t)X(t)\,dt ,
$$
其中 $C_1$ 固定得足够大，使得 $\|m_n\|\le1$ 且下式成立。对 $\lambda>0$ 有
$$
   \|m_n(\lambda)^*\Omega\|,\quad\|m_n(-\lambda)\Omega\|
       \le\exp(-c_0\sqrt\lambda)
                             \min(1,(C_0n/\lambda)^n),                \tag{4}
$$
两者都只用物理正能谱。特别地，第二项可以直接取 $w$ 的内积。

在 $C_0 n\le\lambda\le n^4$，将 (4) 代入 (2)，用
$l=c_0\sqrt\lambda+n\log(\lambda/(C_0n))\le C n^5$
及 (1)，得
$$
        |\langle w,m_n(\pm\lambda)\Omega\rangle|
          \le C(C_0 n/\lambda)^{c_1 n/\ell(n)} .
$$
当 $\lambda>n^4$，只取 $l=c_0\sqrt\lambda$ 已给出 $C e^{-c_2\lambda^{1/3}}$。事实上 (1) 迭代给 $\ell(s)\le C(1+\log s)^C$。在角区问题中可仅取自伴 $Y$ 测试，所需向量相同。

为估计 $k$ 次导数，取
$n=\lceil K(k+1)\ell(k+1)\rceil$。
当 $K$ 为充分大的固定数时，对一切充分大的 $k$，有 $c_1 n/\ell(n)>k+2$，因为 $n<(k+1)^2$ 最终成立，故 $\ell(n)\le C_\ell\ell(k+1)$。在 $\lambda=C_0 n,n^4$ 处分开 Fourier 逆积分。前两段给 $C(C_0 n)^{k+1}$。尾段由 $n^{4/3}\gg k\log n$，在整个尾上 $\lambda^k\le e^{c_2\lambda^{1/3}/2}$，故只给有界项。因为 $\chi_n=1$ 在 $J$，对 $X$ 和 $X^*$ 分别计算可得
$$
 \begin{split}
   F(t)&=\omega([X(t),Y]),\\
   \sup_{t\in J}|F^{(k)}(t)|
           &\le C^{k+1} k!\,\ell(k+1)^k
            \le C_*^{k+1} k!\prod_{j=1}^k\ell(j)=:M_k .              \tag{5}
 \end{split}
$$
最后一式中 $j\ge\sqrt{k+1}$ 时用 (1)，其余 $O(\sqrt k)$ 项只损失 $\ell(k+1)^{O(\sqrt k)}\le C^k$。有限个小阶导数用固定的大 $n$ 即可。

## 零点的传播

下面直接给出 (5) 所用的准解析性论证。$a_j=M_j/M_{j-1}=C_* j\ell(j)$ 非减，取连续函数
$$
           B(x)=\sup_{j\ge0}
                        |F^{(j)}(x)|/(e^j M_j),\qquad x\in J .
$$
尾部由 $e^{-j}$ 一致控制。对任意 $q\ge1$，在 $x$ 将 $F^{(j)}$ 展开到 $q-1$ 阶总导数，对余项用 $M_q$，即得
$$
          B(y)\le\max(B(x),e^{-q})\,\exp(e a_q |y-x|) .
$$
具体地，第 $j+l$ 阶的项除归一因子后至多为 $B(x)(e a_q|y-x|)^l/l!$，积分余项以 $e^{-q}$ 替代 $B(x)$。$j\ge q$ 时直接由定义取得该界。

若 $B$ 从一点的零值走到另一点的正值，按顺序看首次达到 $e^{-q}$ 及 $e^{-q+1}$ 的位置，两者间距至少为 $1/(e a_q)$。对所有充分大的 $q$ 求和，由 (1) 超过 $J$ 的长度，矛盾。这就把任何一个无限阶零点传到 $J$ 的全部点。最后在 $I$ 中扩大 $J$ 即得结论。

尤其，哪怕只有
$|\langle w,m\Omega\rangle|\le C\|m^*\Omega\|^a$
在单位球成立，对某个很小的 $a>0$，也有实解析性，此时 (5) 可取 $\ell=1$。这些估计未给出真实角区读数的 (2) 或 (3)。
