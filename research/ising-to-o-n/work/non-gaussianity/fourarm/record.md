# 上纪录附近四个初段的格点幂界

**研究推导，待复核。** 取三维临界自由 XY 的 W、无纯接触和任一普通上纪录 $R$。记 $g_r,b_r^2$ 为普通、二荷轴值，$m_r=r^3 b_r,\ q_r=b_r/g_r$。写
$$
     A_R=2+\sup_{l\le R}X_l/l^{3/2},\qquad
     V_l=l^{3/2} b_l,\qquad h=R/r,\qquad Z=1+V_R/V_r .
$$
在[固定八倍端距](../angular/test.md)的同一份流中，两条从 $0$ 到 $8re_1$ 的开链从两根各读到最大范数距离 $r$。用 $S_{\min}$ 表四个初段**实际时间的最小值**，此处没有除以 $m_r$。有源概率的分母为 $b_{8r}^2$。

## 结论

对任意小的 $\epsilon>0$，存在 $a_0>0$，使
$$
        \boxed{\quad
             \Pr\{S_{\min}\le m_r/u\}
                \lesssim_\epsilon
                     h^\epsilon Z^{1+\epsilon} u^{-1/10+\epsilon}
                         \qquad(1\le h,u\le r^{a_0}).
              \quad}                                                \tag{1}
$$
所以在[二次对数检验](../angular/threshold.md)的整个窗口内都可用。这里只取 $r\le R$。若 $r=R$，有某个 $\nu>0$，使所有 $u\ge1$ 上有 $C u^{-\nu}$ 的上界。步数版同样适用。进一步在任意普通上纪录，
$$
          \boxed{\quad
                 R b(R)\lesssim_\epsilon
                        1+(A_R^4 q_R)^{19/10+\epsilon}.
           \quad}                                                    \tag{2}
$$
$b(R)$ 是[角流谱](../../ward/step.md)的记号，和 $b_r$ 不同。仍未得到四段**同时**快离所需的二次低尾。

## 内点时间的半径损失

在[普通桥内点 (1)](middle.md#结论)用 $r$ 作本地尺度。对 $r^{-a_0}\le t\le1$，$h\le r^{a_0}$，有
$$
                         \mathcal A(F_t)
                            \lesssim_\epsilon h^\epsilon
                                                 t^{1/5-\epsilon}.   \tag{3}
$$
这里用[两种终端](stop.md)的普通磁端和，$F_t$ 是从同号根出发两头中任一头在 $t m_r$ 前出盒的指示。与[典型时刻切口 (2)](mark.md#切回一个普通标记)相同，平移后把标记放在起点小窗上，两个磁端在稍大的远窗上，故只须使用普通桥内点估计。其余下列参数选择均在格点上完成。

具体取 $\delta=t^{2/5}$，固定大 $L$，将[前缀附近](middle.md#前缀附近)的小间隔倍率改为 $d=(\delta/h)^L$。$t$ 较大时可直接用总质量。上述内点证明中，真实小盒命中只用固定比例的壳上二点比较；大盒内三次矩用两外腿相对矩，也只用全区间界。唯一需要顶层常数的是该页 (3)，它在本地尺度上的右侧可用 $C(h/\delta)^P d^\gamma$。事实上换成 $g_i/g_r\lesssim h^{3/2}(r/i)^{3/2}$、$b_i/b_r\lesssim h^{7/4}(r/i)^{7/4}$ 时，[较短端距的体积证明 (4)](../interiorbox/initial.md#全格的较短端距)只改变固定次幂。大分离距离仍可压到两端距离以下，极内层截断半径相对于 $r$ 仍取 $r^{-1/2}$。先选 $L$ 使这项即使乘 $\delta^{-4}$ 仍不超过 $C\delta^4$。再选 $a_0$ 足够小使 $d r\ge\sqrt r$。在离前缀有空隙的两次换端中只多付
$q_{\lfloor dr\rfloor}/q_r\lesssim_\xi (h/\delta)^\xi$，其中 $\xi>0$ 任意，在 $L$ 固定后用[区间荷比 (7)](../spectrum/transfer.md#普通二点与荷二的区间比较)。按端距近于 $\delta r$ 的体积另付 $C\delta^3$。这证明 (3)。

## 同点转移中的振幅损失

对 $s\le r$ 有
$$
           b_s/b_r\lesssim_\xi
                    Z h^\xi (r/s)^{3/2+\xi} .                       \tag{4}
$$
这是 $V_s\lesssim_\xi (R/s)^\xi V_R$。在[缩近负磁窗 (1)](local.md#缩近负磁窗后去掉四阶亏损)的证明中，固定比例的子盒同样可用 (4)，不改 $Z,h$。取 $\xi>0$ 很小，记 $D_*=Zh^\xi$。对任意固定 $0<\eta<1/2-\xi/3$，两个关键的小集估计分别改为
$$
 \begin{gathered}
       \frac1n\sum_{x\in E} R_x
                       \lesssim D_* (|E|/n)^\eta ,\\
       \frac1{2m_{r'}}\sum_{x\in E} C_J(2x-w_1-w_2)
            \lesssim_p D_* (|E|/n)^\eta B^{1-1/p}(A+H)^{1/p}.
 \end{gathered}                                                      \tag{5}
$$
这里 $r'\asymp r$ 是具体子盒的边长，$n=(r')^3$，其余为[分层](level.md)的局部量。第一式直接用该页 (2) 的第一行证明，只在最后把小集等体积尺度的 $m$ 换成 $m_{r'}$，代入 (4) 一次。第二式用[双弱端小集时间 (2)](sparse.md#小集在双弱端时间矩中的费用)，其分离项中第 $p$ 阶只需代入 (4) 的 $p$ 次幂，开根后同样为 $D_*$，底层亦可用该界。普通高矩 $Z\lesssim A+H$ 在[原来的记号](pair.md#合并两种时间)中已经由全区间比较固定，其常数与本页振幅比无关。

在 $R_x>K$ 上用第一式取体积，再代入第二式，令 $\theta=\eta/(1-\eta)$，费用为
$$
             C D_*^{1+\theta}K^{-\theta}
                             B^{1-1/p}(A+H)^{1/p}.
$$
其余部分完全按[缩近负窗 (6)、(7)](local.md#内端附近的时间)，那里只用全区间比较。于是任给小 $\omega>0$，选 $p$ 充分大，得无格距余项的
$$
          H\lesssim K^{1+\omega} A+
                    D_*^{1+\theta+\omega}K^{-\theta} B
                    \qquad(1\le K\le c r).
$$
取 $t=1/u$，$K=D_*u^{1/10}$。因 $b_R\le b_r$，$Z\le1+h^{3/2}$，故缩小 $a_0$ 后 $K\le cr$，有界尺度另计。按[共同首段 (3)](stop.md#首段的公共测度)积分，$\mathcal B(F_t)\lesssim1$，$\mathcal A(F_t)$ 用 (3)，先取 $\theta$ 任意接近一，再把定点插值、$\omega,\xi$ 和 (3) 的各小损失选得足够小。由[两端互换及插值 (2)](tail.md#一枚固定远端和远端窗口)得到 (1)。

$r=R$ 时，$r^{a_0}\le u\le r^4$ 可用单调性取得某个正幂；$u>r^4$ 时第一份停留小于 $m_r/u$ 的概率至多 $C m_r/u\le C u^{-1/4}$，由单纯形边缘及[有源半度矩](../angular/root.md#一个根步数的低尾)即可。取并得到全部 $u$ 的结论。

## 角流上界

按[四段检验的窗口截断](../angular/four.md#缩短所需的尺度窗口)，$A=A_R$，$1\le r\le R/128$，
$$
      \Pr\{S_{\min}^{\rm step}\le m_r/u\}
                \lesssim A^C\exp[-c u^2/(A^6 V_r^2)] .
$$
此处 $S_{\min}^{\rm step}$ 是最小步数，故亦可用 (1)。取[二次对数检验 (1)](../angular/threshold.md#结论)中的 $\eta=1/2$、$\gamma=10$。因 $V_r\lesssim A$，$u^2(1+\log u)^{10}$ 乘上述概率的上确界至多 $C A^{10}$。故 $r<R/A^{30}$ 的总贡献有界。余下尺度取
$$
                          U_r=C_1 A^3 V_r\sqrt{\log(2+A)} .
$$
若 $u>\max(1,U_r)$，取 $C_1$ 足够大，指数项在加上 $u^2(1+\log u)^{10}$ 后仍有常数界。$A=R^{o(1)}$，所以余下全部参数都可用 (1)，即使四段同时快离也可只对最小步数取上界。对 $U_r\ge1$ 的部分，其费用在乘尺度求和权以前至多
$$
               C_\xi h^\xi Z^{1+\xi}
                          (A^3 V_r\sqrt{\log(2+A)})^{19/10+2\xi}
$$
于任意小 $\xi>0$。由于 $Z V_r=V_r+V_R\lesssim_\xi h^\xi V_R$，余幂正，故总和至多
$$
             C_\xi\left[1+
                (A^4 q_R\sqrt{\log(2+A)})^{19/10+2\xi}\right].
$$
这里只用 $V_R\lesssim A q_R$ 及几何求和。由[浅层估计](../speed/layer.md)在上纪录有 $q_R\gtrsim A^{-3}$，所以可以把对数并入任意小的幂，得到 (2)。
