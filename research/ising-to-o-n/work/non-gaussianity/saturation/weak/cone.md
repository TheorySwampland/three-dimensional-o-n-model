# 一段锥势的无条件倒数长度上界

**研究推导，待复核。** 取[末端可见性](visible.md)的 $p=1+\eta>1$ 长段纪录。以下用 $k$ 表固定的二进层数，先取格距极限，随后才让 $k$ 增大。$X_l$ 为磁化率盒和，$L$ 为以 $m_R$ 定标的真实时间。用[长段锥势](../../growth/cone.md)的角形，给 $0<c<1$，任意单位方向 $e$，定义
$$
      Y_{u,e}(x)=\{y:u<|y-x|_2<2u,\quad e\cdot(y-x)>c u\}.
$$
连续和格点位置都按 $1/R$ 为格距。给定一个紧支于 $D$ 的非负光滑切口窗 $\chi$，取 $j_0$ 固定充分大，使 $j\ge j_0$ 的壳仍在 $D$ 中。

* 在 $N=3,4$，按[带一枚实际时间的单弱桥](cut.md)取 $\mathbb M_R$，从弱端出发，切口位置 $I_t$。则对每个固定 $V>0$，
$$
 \boxed{\quad
  \limsup_R\int
       \sup_e\exp\!\left[-V\sum_{j=j_0}^k
         \frac{X_R}{X_{2^{-j}R}}\,L_{<t}(Y_{2^{-j},e}(I_t))\right]
                         d\mathbb M_R \ \lesssim_{V,c}\ k^{-1}.
       \quad}                                                       \tag{1}
$$
* 在 $N=3,4$，同一公式改成用真实终点 $B$ 和整条弱桥的时间，测度取 $\chi(B)d\nu_R$。则右边要加上
$$
                       \int\chi\,d(h-\lambda/\alpha),               \tag{2}
$$
也就是[没有内区时间的质量](visible.md)。若只看极限中的正时间部分，不付这一项。格点测度仍按实际的 $W$ 归一。

三分量时使用[外侧指定位置](exposed.md)的次序恢复。在 (3) 的交叉矩中，负误差由[反序主项](single.md#一处加大到平方根)控制。常数还可依赖纪录常数、$\eta$、固定窗和内区几何。在 (1) 中允许按切口、历史乃至整条桥选择法向。这个结果给单弱桥的真实切口一段非平凡损失。尚未达到[长段所需的指数保留率](../../growth/long.md)，也没有将配对的普通端窗 $f$ 换成第二根任意弱的腿。

## 固定层数中有正比例的好壳

沿[共同磁链极限](../../tensor/apply.md)取 $G,K,\alpha$。令 $\rho=3-p<2$，$\rho<\rho'<3$，$a_j=\log_2 G(2^{-j})-\rho' j$，称 $j$ 合格若 $a_j=\max_{i\ge j} a_i$。由普通纪录有 $G(u)\lesssim u^{-\rho}$，故 $a_j\le C-(\rho'-\rho)j$。由 Yukawa 混合有 $G(u/2)\ge2G(u)$。于是后缀最大值在每一步下降至多 $\rho'-1$，且只在合格步下降。利用 $G(1)=1$，从 $j_0$ 至 $k$ 的合格步数 $n_k$ 至少为 $c_0 k-C_{j_0}$。

对这些 $u=2^{-j}$ 有
$$
        G(a)\lesssim (u/a)^{\rho'}G(u)\quad(0<a\le u),\qquad
        \lim_R X_{uR}/X_R\asymp u^3G(u).
$$
第二式用[单列盒和](../../growth/cone.md#在当前尺度读连续时间)以及径向积分。取任一非负光滑概率密度 $\varphi$ 支撑在开锥壳 $Y_{1,e}(0)$ 的内部，$I_u=\int \varphi_u G$，则 $I_u\asymp G(u)$。确实对 $1\le a\le 3$，用 $uG(u)$ 的 Laplace 表示，$G(u/2)\lesssim G(u)$ 使按 $e^{-m u}$ 加权的质量参数 $m u$ 以统一高概率有界，故 $G(au)\gtrsim G(u)$。同样在 $u/2\le a\le 3u$ 上有 $|G'(a)|\lesssim G(u)/u$，用指数尾及 $G(u/4)$ 比较。于是
$$
      \frac{X_R}{X_{uR}}\mathbf1_{Y_{u,e}(x)}(y)
          \ \ge\ c_1\,\frac{\varphi_u(y-x)}{\alpha I_u}
$$
在所取列上充分大 $R$ 时成立，$c_1>0$ 与 $u$ 无关，格距门槛可依赖固定的 $k$。取有限个法向及稍窄的锥，每个原方向的锥都包含其中一个，最后按这些固定法向求和即可。

这里的合格步可代替[先前的选壳](shell.md#取壳)。因为 $\sqrt K\asymp G$，每个 $u$ 对 $a\le u$ 有相同的二荷合格性，常数统一。传回格点时，对 $a$ 非常小的部分用 $R$ 的 $\rho$ 合格性和 $\rho'>\rho$，其余有限二进层逐一取限。

## 切口较早侧的定量比较

用固定的上述 $\varphi$，在每个合格壳读 $Z_u^-(t)$。不需 $\varphi$ 径向对称，因只读较早侧。设 $M=\int\chi(x)p_f(x)\lambda(dx)$。对 $s\le r/8$ 的两个合格壳，有
$$
 \begin{aligned}
       \int Z_r^-\,d\mathbb M&=M+O(r),\qquad
                    \int (Z_r^-)^2\,d\mathbb M\le C,\\
       \int Z_s^- Z_r^-\,d\mathbb M&=M+O(r+s/r).
 \end{aligned}                                                       \tag{3}
$$
这里 $\mathbb M$ 表取极限的固定阶读数。第一式利用 $\chi p_f$ 的一阶导数和壳的质量一，第二式用[三次胞时间 (1)](cell.md)。按[前侧交叉矩 (3)](cut.md#先处理较早一侧)，误差及反序的上界 $C I_r/I_s\lesssim s/r$。在保留项中，较早处于外壳 $a$，随后内壳 $b$，切口 $x$。将 $G(a-b)$ 换成 $G(a-x)$ 只付 $C(s/r)I_r$，除以外壳规范后积分，用 $\lambda$ 的局部总量界即得。内壳的 $\varphi_s G/I_s$ 恰为概率。

因此合格壳上 $S=\sum_u Z_u^-$ 满足
$$
                  \int (S-n_k)^2\,d\mathbb M\le C k .
$$
相邻三档只用 Cauchy，其余的 $s/r$ 及 $r$ 各自双重求和至多 $C k$。在 $S<n_k/2$ 上用二阶界，在其余上付 $\exp(-c_1 V n_k/2)$，即证 (1)。所有比较都可先在格点用连续小窗的和，再对其取极限。从未要求原锥的边界对每份路径都无时间。

## 真实终点

对 $B$ 处的壳，改用 $Z_u=L(\varphi_u(\cdot-B))/(\alpha I_u)$，并以 $\chi(B)$ 读数。令 $M'=\alpha^{-1}\int\chi\,d\lambda$。由[一访及壳高矩](shell.md)，一次为 $M'+O(u)$，二次有统一上界。两壳交叉矩只需有序二访。外壳先于内壳时，用同一个核导数估计得 $M'+O(r+s/r)$。内壳先于外壳时，两份核都至多 $C I_r$，故付 $C I_r/I_s$。在内区零时间的部分所有壳都为零，在正时间部分的总质量恰为 $M'$，由[末端可见性 (1)](visible.md)。在后者上作相同的二阶计算，得到带 (2) 的命题。
