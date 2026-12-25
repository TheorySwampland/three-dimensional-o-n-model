# 单个高斯磁窗在任意其它磁窗中分出独立高斯项

**研究推导，待复核。** 有限零场铁磁球面图的任意序列，任意固定有限整数 $N\ge2$，允许不同的确定半径。下面只要求一枚非负窗的第四亏损趋零。其它窗不必由这枚窗覆盖，也不要求在几何上远离。

## 结论

令 $\mathbf X_i=\sqrt2 s_i$ 含实际半径，以 $X,Y$ 记其中两根实轴，$z=(X+\mathrm iY)/\sqrt2$，记 $V(g,h)=\langle X_g X_h\rangle$。设 $F\ge0$，
$$
      V(F,F)=1,\qquad 1-\tfrac13\langle X_F^4\rangle\longrightarrow0.
$$
另给固定有限枚 $g_j\ge0$，$V(g_j,g_j)$ 一致有界。记 $\rho_j=V(g_j,F)$。任意联合弱极限中，
$$
   \boxed{\qquad
      \mathbf X_F \ \text{为标准向量高斯，与整份}\
                \big(\mathbf X_{g_j}-\rho_j\mathbf X_F\big)_j\
                             \text{独立}.
                 \qquad}                                            \tag{1}
$$
式中取了 $\rho_j$ 的共同极限。按正负部拆分时允许 $g_j$ 有号，只须 $V(|g_j|,|g_j|)$ 有界。特别对任一这样的窗 $g$ 及任意固定实数 $u$，
$$
       \langle X_F e^{uX_g}\rangle
                -u V(F,g)\langle e^{u X_g}\rangle\longrightarrow0 .   \tag{2}
$$
这里 $X_g$ 本身允许有非高斯极限。(2) 是随后[混合一访](regress.md)所需的方向。

## 在一根轴上加场以后

以下取任一共同极限，省略子列。每根实磁腿有[单窗次高斯上界](../amplitude/tilt.md#一根外腿的高阶相对估计)，联合实指数矩及多项式乘指数都可取限。$X_F$ 为标准高斯，由[零点交错](../traceaxis/tilt.md#与普通源相同的交错)中的单窗乘积可见，所有根参数的平方和正是第四亏损。整体旋转给出 $\mathbf X_F$ 的标准向量高斯律。

记 $\mathbb E_s$ 为极限律按 $e^{sX_F-s^2/2}$ 倾斜，$s$ 为实数。$m$ 枚任意色的 $g$ 腿乘积在此律中的均值是关于 $s$ 的次数至多 $m$ 的多项式。对同一平面这是[有限磁阶 (1)](../tensor/flag.md#按固定标签逐次加一条腿)的直接应用。说明允许不同横色的理由。

把每条腿线性分解为
$$
         (e_X+\mathrm i u)\cdot\mathbf X_{g_j},
                        \qquad u\perp e_X,\quad |u|\le1 .
$$
允许各条使用不同的实向量 $u$。两个此类方向的双线性内积为 $1-u\cdot u'\ge0$，和 $e_X$ 的内积为一。因此依次插入各腿后，关于场强 $s$ 的 Taylor 系数由实色配对非负。给每条腿用独立变量 $w$，$\Re w>0$，则该变量在轴向贡献 $\Re w$，在横向虚部贡献 $(\Re w)u$，均须再乘相应非负格点窗。故 $s$ 的右半平面与各 $w$ 的右半平面共同落在[球面锥管](../../continuity/cone-source.md#实铁磁图)的闭包内。
先给轴源加处处正的小量，对稳定多项式逼近在 $w$ 上逐次微分并特化于零，再撤去小量。相邻两行的比在 $\Re s>0$ 有非负实部，正是该处另沿 $w$ 的一次对数导数。有限图上可先补严格正的小边及小窗，使所有前缀在 $s=1$ 的值严格正，再按图取任意精度。于是[相邻比及极点消去](../tensor/flag.md#线性项和有限个极点)逐字适用。多项式结论只要求最后一行在一处有界，此处由磁矩上界满足。

## 方差不随轴场改变

固定一枚非负 $g$，写 $W=z_F,\ U=z_g,\ \sigma^2=V(g,g),\ \rho=V(g,F)$。由上一节以及奇偶性，
$$
        \mathbb E_s U=\rho s/\sqrt2,\qquad
        \mathbb E_s |U|^2
             =\sigma^2+\tfrac{s^2}{2}
                    (\mathbb E |U|^2|W|^2-\sigma^2).
$$
第二个二次系数用零场平面平均 $\mathbb E |U|^2X_F^2=\mathbb E |U|^2|W|^2$。令 $a\ge0$，固定反向磁源 $\bar W+a\bar U$ 后用[同号 Rayleigh](../tensor/field.md#有限图的单边式)，得
$$
        \tfrac12\mathbb E[WU(\bar W+a\bar U)^2]
                          \le(1+a\rho)(\rho+a\sigma^2).
$$
在 $a=0$ 取等，因 $\mathbb E[U e^{s X_F}]=(\rho s/\sqrt2)e^{s^2/2}$ 的三次系数与平面旋转给 $\mathbb E WU\bar W^2=2\rho$。取右导数，
$$
                    \mathbb E |U|^2|W|^2\le \sigma^2+\rho^2 .
$$
另一方面 $\mathbb E_s|U|^2\ge\rho^2s^2/2$ 对一切固定实数 $s$ 成立，只能处处取到所需二次系数。故两实色的方差之和恒为 $2\sigma^2$。各自是非负多项式，便各自等于 $\sigma^2$，亦即
$$
  \mathbb E_s(X_g-\rho s)^2=\mathbb E_s Y_g^2=\sigma^2.             \tag{3}
$$

## 横向控制纵向的中心矩

若 $\sigma=0$ 可略过该窗。对任一实 $s$，在有限图先加 $sX_F$，再在横轴看 $Y_g$。由[轴上无场的实根](../../continuity/last-axis.md#实根处的权重)，它的矩母函数至多为同方差的高斯矩母函数。格距或图列取限后按 (3)，选固定 $a>0$，有
$$
                           \sup_{s\in\mathbb R}
                                 \mathbb E_s e^{aY_g^2}\le 2 .
$$
这里先传逐个实参数的线性矩母函数，再对极限律作高斯积分，$a$ 只需依赖 $\sigma$。

置 $H(t)=\log\mathbb E_s e^{t(X_g-\rho s)}$。记 $\mathbb E_{s,t}$ 为再加 $tX_g$ 的期望。$Y$ 仍无场，故[只留一根轴 (1)](../../continuity/last-axis.md#两个比较)给
$$
          H''(t)\le\mathbb E_{s,t} Y_g^2
               \le a^{-1}\big(\log2+tH'(t)-H(t)\big) .            \tag{4}
$$
第一式先在图上用逐点协方差比较并以非负 $g$ 求和，固定 $s,t$ 后可取限。第二式是相对熵不等式，直接把 $\mathbb E_s e^{aY_g^2}$ 写成 $\mathbb E_{s,t}$ 再取对数 Jensen 即得。$H(0)=H'(0)=0$ 且 $H\ge0$，对 $H(\pm t)$ 分别在 $0\le t\le1$ 上用 (4)，乘 $e^{-t^2/(2a)}$ 后积分，得 $H(\pm1)$ 有与 $s$ 无关的上界。

所以 $\mathbf X_g-\rho s e_X$ 在 $\mathbb E_s$ 下的所有固定矩对实 $s$ 一致有界。对各窗、各轴合用 Hölder，所有这些中心读数的混合矩均为有界多项式，只能为常数。它们与 $s=0$ 时一致，指数可积给出联合律。把 $e_X$ 取成任意轴，即
$$
  \mathbb E\exp\left(t\cdot\mathbf X_F+\sum_j u_j\cdot\mathbf X_{g_j}\right)
    =\exp\left(|t|^2/2+\sum_j \rho_j u_j\cdot t\right)
                    \mathbb E\exp\left(\sum_j u_j\cdot\mathbf X_{g_j}\right).
$$
以 $t-\sum_j\rho_j u_j$ 代 $t$ 即得 (1)。直接在原式取一次导数给出 (2)。
