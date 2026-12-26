# 局部条件均值为零且总磁响应非退化的测试

**条件原格推导，待复核。** 三维最近邻 $\beta_\chi$ 全格零场自由 XY。本组推导假设

* W，存在[非零磁场全格距极限](../normalization.md)。
* H，[标准柱的固定端角曲率](../../os/vector/twist.md)一致有界。

不要求共形性、开壳分隔或单盒磁恢复。令 $S_x=\sqrt2\,s_x$，$G(x)=E[S_x^1 S_0^1]$，$X_r=\sum_{x\in Q_r}G(x)$，$a_r^2=X_r/r^3$，$Q_r=[-r,r]^3\cap\mathbb Z^3$。W 给出 $a_r^2$ 按 $-2\Delta$ 正则变化，$1<2\Delta<3/2$。固定
$$
          1<p_-<2\Delta<p_+<3/2,\qquad
  c (R/l)^{p_-}\le a_l^2/a_R^2\le C (R/l)^{p_+}
                                     \quad(1\le l\le R).             \tag{1}
$$
以下只用 W 的这个二点后果和固定倍率极限。记 $\mathscr E_r$ 为 $Q_r$ 外的全部真自旋。

## 结论

对所有充分大 $r$，存在两枚实测试 $W_c$，$c=1,2$，只读 $Q_{r+1}$，有
$$
    E[W_c\mid\mathscr E_r]=0,\qquad \|W_c\|_p\le C_p
                                       \quad(1\le p<\infty) .        \tag{2}
$$
定义真实响应
$$
         w_c^a(u)=E[S_u^a W_c\mid\mathscr E_r],\qquad u\in Q_r .
$$
它只读 $Q_r$ 的外邻点，且
$$
  \boxed{\quad
        \sum_{u\in Q_r} E w_c^a(u)=\delta_{ac} r^3 a_r,\qquad
        \sum_{u\in Q_r}\|w_c^a(u)\|_\infty\le C r^3 a_r .
        \quad}                                                       \tag{3}
$$
本页没有用给定外角的密度下界。响应的非退化是对外角平均后得到的。它将用于[同时提取各个尺度的二次系数](moment.md)。

## 一臂与局部增压

给定一批真自旋后，在距离这些点至少 $d\ge1$ 的点 $u$，
$$
            \left|E[S_u\mid\text{已给角}]\right|\le C a_d.          \tag{4}
$$
确实可再给出 $u$ 周围半径为 $d$ 的小固定比例的盒外全部真角。由[任意角度与全对齐比较](../../ising-ii/annulus/twist.md#任意角度与全对齐比较)，模由边界全对齐时的磁化控制。此时用[正边界一臂 (5)](../../os/vector/twist.md#同样的柱体给出完整体积的一臂估计)、H 和固定倍率可比。有限小 $d$ 用有界性。

取 $I=Q_{\lfloor r/4\rfloor}$，
$$
        H_c=(r^3 a_r)^{-1}\sum_{i\in I} S_i^c,\qquad
                   L_c(t)=\log E e^{tH_c}.
$$
在给定 $\mathscr E_r$ 的条件律上加 $tH_c$ 倾斜，$t\ge0$，以 $E_t^\xi$ 表给定外角 $\xi$ 的相应期望。对 $u\in Q_r$、$d(u)=1+r-|u|_\infty$，有
$$
              |E_t^\xi S_u|\le C(a_{d(u)}+t a_r),\qquad
              E[e^{tH_c}\mid\mathscr E_r]\le e^{C(t+t^2)} .        \tag{5}
$$
第一式可把边界及所加正场全对齐。记对齐之后的原边界场为 $h$，新场为 $k$。由 Ward 行和及[横向核随正场不增](../../lee/response.md)，
$$
              K_{h+k}(h+k)\le K_h h+K_0 k
$$
逐点成立。原边界磁化用 (4)，新项增边到全格后的行和至多 $C t X_{3r}/(r^3 a_r)\le C' t a_r$。对 $I$ 求和再沿场积分即得第二式。

## 在核心中取得任意大的平均增量

给定任意固定 $L<\infty$，存在固定 $t$ 使所有充分大的 $r$ 有 $L'_c(t)\ge L$。事实上在 $I$ 中放 $m^3$ 个边长 $l=\lfloor r/(4m)\rfloor$ 的不交子块，$m$ 先固定。令 $H_j$ 是用相同的 $r^3 a_r$ 作分母的各子块第一色或第二色和。在同一色上，Ginibre 正关联及非负磁场增压给
$$
                 L_c(t)\ge\sum_j \log(1+t^2 E H_j^2/2).
$$
这里可直接将指数按各点整数余弦展开，系数非负。子块内的盒和给 $E H_j^2\gtrsim (l/r)^6 a_l^2/a_r^2\gtrsim m^{-6+p_-}$。取 $t=C_0 m^{3-p_-/2}$，由凸性 $L'_c(t)\ge L_c(t)/t\gtrsim m^{p_-/2}$。取大 $m$ 即得。

先定义
$$
       W_c^0=\frac{e^{tH_c}-E[e^{tH_c}\mid\mathscr E_r]}
                          {E e^{tH_c}} .
$$
(5) 和 Jensen 给出 (2)，并给
$$
       |E[S_u^a W_c^0\mid\mathscr E_r]|\le C_t a_{d(u)} .
$$
用 (1) 和 $p_+/2<1$ 逐深度求和，得到 (3) 的第二项。对第一项，颜色不同则整体反射给零。相同颜色时，核心 $I$ 对归一化总响应的贡献为
$$
    E[H_c W_c^0]
          =L'_c(t)
             -\frac{E[e^{tH_c} E(H_c\mid\mathscr E_r)]}{E e^{tH_c}}
          \ge L-C ,
$$
末项用 (4)。在 $Q_r\setminus I$ 的贡献可以用**与 $t$ 无关**的常数控制。确实给定 $I$ 与 $\mathscr E_r$ 的全部真角以后一项中的指数已经确定，另一项只依赖 $\mathscr E_r$。对 $u\notin I$ 用 (4)，按距这两个集合中较近者的距离逐层求和。所得至多 $C r^3 a_r$，与两个非负改权各自积分为一合用即得。现在固定大 $L$，令 $W_c$ 等于 $W_c^0$ 除以所得归一化总响应，分母至少为一，两色相同。条件均值只依赖最近邻边界，证明全部结论。
