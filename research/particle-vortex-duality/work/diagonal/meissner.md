# 固定格距的小外磁场平台

**研究推导，待复核。** 取[贯穿磁通的指数区](thread.md#结论)的 $t\le t_{N,{\rm H}}$ 和同一类共同容许边长。$K$ 是三个坐标截面上的整数磁通，$\sum_p X_p=nK$ 表示每一方向把 $X=F/(2\pi)$ 在所有平行面上求和。实向量 $h$ 为按格步取的外磁源，作用在原权上乘 $\exp(nh\cdot K)$。物理常值源 $H$ 对应 $h=\epsilon H$，见[单位磁通的格距因子](../gauge/source.md#参数和测试)。

## 结论

每个给定的 $N$ 存在与该层边长无关的 $\xi_N>0$，对全部充分大共同容许环面同时有
$$
  \begin{aligned}
    &\mathbb E_t\!\left[e^{\xi_N n\|K\|_1}
                         \mathbf1_{\{K\ne0\}}\right]
                                      \le e^{-\xi_N n},\\
    &-\log z_k(t)\ \ge\ \xi_N n\|k\|_1
                                  \qquad(k\in\mathbb Z^3),\\
    &\sup_{|\Re h_i|\le \xi_N}
              \big|\mathbb E_t e^{nh\cdot K}-1\big|
                                     \le 2e^{-\xi_N n}.
  \end{aligned}                                                       \tag{1}
$$
$z_k$ 为[相对零周期的配分比](winding.md)。特别小实外场产生的压强增量为零，且整个有限环面改权前后的概率总变差随 $n$ 指数消失。可取统一的 $\xi_N$ 用于全部 $t\le t_{N,{\rm H}}$。这里的 $\xi_N/\epsilon$ 尚无独立于 $N$ 的正下界。对于单位周期本身，[两截面二阶矩法](thread.md#两个相距半圈的截面)另给出不随格距退化的物理下指数率。

## 短虚周期

先在[参考层有限体积真空](thread.md#传给冻结层及比较阈值)加固定的正质量平方 $v$，严格在其稳定区间内。此时有[复无零盘](disc.md#结论)。固定一个方向，令
$$
           L_n(z)=\log\mathbb E_{\rm ref} e^{znK_i},\qquad L_n(0)=0
$$
为 $|z|<r$ 中的全纯对数，$r>0$ 可随参考层改变。在该盘内
$$
       \Re L_n(z)
                    \le \frac{g^2 n^3}{8\pi^2}(\Re z)^2
$$
由[真实曲率高斯支配](../gauge/source.md#极限和全阶界)直接作用于 $nK_i$。故在半径 $r/2$ 上 $|L_n|\le C_r n^3$。例如取严格大于上述实部上界的 $A=C_r n^3$，对 $L_n/(2A-L_n)$ 用 Schwarz 引理即可。

因为 $K_i$ 取整数，指数期望有虚周期 $2\pi\mathrm i/n$。其在虚轴且在圆盘中为正实数，因反号对称、原点为一且无零。故在两个相邻平移盘的交内，全纯对数也有该周期，沿虚轴定常数再用解析唯一性即可。对充分大 $n$，于是可以把 $L_n$ 在 $|\Re z|\le r/4$ 上按此虚周期延拓，仍有 $C_r n^3$ 上界。其 Fourier 级数为
$$
                   L_n(z)=\sum_{j\in\mathbb Z} a_j e^{j n z},
    \qquad |a_j|\le C_r n^3 e^{-|j|nr/4}.
$$
系数界将一个周期的积分移到对应的实部边界即可。由 $L_n(0)=0$，常数项亦至多 $C'_r n^3 e^{-nr/4}$。因此在 $|\Re z|\le r/8$，
$$
              \left|\mathbb E_{\rm ref} e^{znK_i}-1\right|
                                 \le C''_r n^3 e^{-nr/8}.           \tag{2}
$$

## 全周期尾及质量比较

取 (2) 的实参数 $z=r/8$。反号对称下左侧为
$\mathbb E_{\rm ref}[\cosh(r n K_i/8)-1]$。$K_i\ne0$ 时括号至少为 $\tfrac14 e^{rn|K_i|/8}$，对充分大 $n$ 成立。而 $K\ne0$ 时有一个非零分量至少为 $\|K\|_1/3$。三个方向求和，得
$$
  \mathbb E_{\rm ref}
       [e^{rn\|K\|_1/24}\mathbf1_{\{K\ne0\}}]
                                      \le C_r n^3 e^{-nr/8}.
$$
按[质量序](winding.md#有限格结论)，原冻结层在 $t\le t_{N,{\rm H}}$ 时每个 $z_k(t)$ 都至多为参考周期比，故
$$
        \sum_{k\ne0}e^{rn\|k\|_1/24} z_k(t)
                  \le C_r n^3 e^{-nr/8}/\mathbb P_{\rm ref}(K=0).
$$
分母趋于一。缩小常数取 $\xi_N>0$ 即给 (1) 的前两行。最后一行把 $(e^{nh\cdot K}-1)$ 限在 $K\ne0$ 即得。对非负实改权，同一估计先取绝对值再取期望，归一因子趋于一，因此总变差也指数消失。
