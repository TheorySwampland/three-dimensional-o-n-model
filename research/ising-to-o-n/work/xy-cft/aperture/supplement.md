# 一般高斯底表上追加信息的同阶预测

**原格推导，待复核。** 用[条件密度矩](rent.md)在实际底表上作一次高阶 Hölder，再用从收缩到超收缩之间的插值。这样在[径向转移](radialheat.md)中可以去掉相邻环之间的空隙，允许任意颜色及任意固定底表强度，并改进追加精度的指数。事件仍然只读弱底表。

## 假设

给出两份高斯报告 $D_*,U$，均读同一真场，各取独立的标准高斯噪声。经独立的私有高斯降级
$$
             D=r_1D_*+\sqrt{1-r_1^2}\,N_1,\qquad
             S=r_2U+\sqrt{1-r_2^2}\,N_2 .
$$
$N_1,N_2$ 是独立标准高斯。允许将任一降级后再作额外的私有处理，但下述底表假设和事件应在处理前检验。假设

* 底表 $D_*$ 的密度 $a$ 相对于同维标准高斯 $\gamma$ 满足 $\int a^l\,d\gamma\le e^{C_l J_0}$，只需任意预定的有限 $l>1$。实际应用可将 $D_*$ 本身按[局部块条件](rent.md#几何与精度)分成 $J_0$ 块，用该文 (1) 的空底表情形。
* $D$ 作底表、$U$ 作 $J$ 个追加块，符合[同一条件 (1)](rent.md#几何与精度)，其各块的归一精度费用为 $\eta_i$。这里允许用该文给出的支撑体积改进。条件矩的证明适用即可，不要求 $D_*$ 与 $U$ 的分块相同。

记 $p>1$ 固定，$q=(1+p)/2$，$u=p/q$。取只读 $D$ 的事件 $H$，设对任意实函数 $h=h(D_*)$，
$$
               \|\mathbf1_H E[h\mid D]\|_u\le\epsilon\|h\|_u .
$$

## 任意插值阶

只要 $r_1,r_2$ 都小于只依赖 $p$ 的固定正数，则任给 $m\ge4$ 及 $g=g(D_*,U)$，
$$
 \boxed{\quad
    \|\mathbf1_H E[g\mid D,S]\|_p
       \le \epsilon^{(1-2/m)/q}\,\|g\|_p
          \exp\left\{\frac{C_p}{m}
                  \left[J_0+\sum_{i=1}^J\Phi(m^2\eta_i)\right]\right\},
        \qquad \Phi(t)=t+t^{1/(1-\gamma)} .
       \quad}                                                       \tag{1}
$$
$\gamma=q_+/(3-q_+)<1$ 来自[原格大阶预测](intense.md#选取目标的半径)。$C_p$ 可依赖固定几何及精度上盖，不依赖 $m,J_0,J,\eta_i$。特别若 $J_0\lesssim J$ 且 $0<\eta_i\le\eta\le1/16$，取 $m=\eta^{-1/2}$ 得
$$
        \|\mathbf1_H E[g\mid D,S]\|_p
                  \le e^{C_p J\sqrt\eta}
                               \epsilon^{1/(2q)}\|g\|_p             \tag{2}
$$
其中 $\epsilon$ 可先用一取小。若 $\eta_i$ 有固定上盖且 $A=\sum_i\eta_i\ll J_0$，取 $m=(J_0/A)^{(1-\gamma)/2}$，指数费用至多为
$C_p J_0(A/J_0)^{(1-\gamma)/2}$。这里 $\ll$ 要使 $m\ge4$；$A=0$ 直接取极限。

## 证明

令 $b_D$ 为给定 $D$ 后 $U$ 相对纯噪声 $\nu$ 的密度，写
$$
         h=E[|g|^q\mid D_*],\qquad
                   f=E[h\mid D]=E[|g|^q\mid D].
$$
第二个等式用 $D$ 的降级只读 $D_*$。给定 $D$，以 $\nu$ 的高斯降级 $P_{r_2}$ 处理 $U$。由[两次降级的首式](radialheat.md#两次降级)，
$$
 \begin{aligned}
   E[|E[g\mid D,S]|^p\mid D]&\le f^u W,\\
     W&=\left(\int b_D^{w(q-1)/(q-w)}\,d\nu\right)^{p(1/w-1/q)}
                \left(\int b_D^{2-2p}\,d\nu\right)^{1/2},
                     \qquad w=(1+q)/2 .
 \end{aligned}
$$

用到的是 $P_{r_2}:L^w\to L^{2p}$ 的收缩和对负幂的 Jensen。由 Hölder 及[底表平均的密度矩 (1)](rent.md#几何与精度)，
$$
                   \|W\|_m\le
           \exp\left(\frac{C_p}{m}\sum_i\Phi(m^2\eta_i)\right).       \tag{3}
$$
具体取 $C'_p m$ 为大于一且大于各幂乘 $2m$ 的数。对两份积分的 $C'_p m$ 次矩分别按 Jensen 放入积分，所需密度实阶的绝对值至多是 $m$ 的固定倍数。由 $\Phi(C'_p t)\le C''_p\Phi(t)$ 得 (3)。

另一端令 $w'=(1+u)/2$。取 $r_1$ 足够小使 $P_{r_1}:L^{w'}\to L^{4u}$ 收缩。由[正反高斯估计](thinning.md#小信噪比)，底表密度的假设给
$$
     \|f\|_{2u}^{2u}
        =\int |P_{r_1}(ah)|^{2u}(P_{r_1}a)^{1-2u}\,d\gamma
        \le e^{C_p J_0}\|h\|_u^{2u}.
$$
确实负次只须把 $r_1$ 再缩小固定倍，用 $1/2$ 次输入及 $\|a\|_2$ 上盖；正次用 $\|a h\|_{w'}$ 再以 Hölder 转到 $\|h\|_{L^u(a\,d\gamma)}$。这里 $\|f\|,\|h\|$ 均在实际报告律下取。

于是
$$
 \begin{aligned}
   E[\mathbf1_H |E[g\mid D,S]|^p]
     &\le\|W\|_m\,\|\mathbf1_H f\|_{u m/(m-1)}^u\\
     &\le\|W\|_m\,
          \|\mathbf1_H f\|_u^{u(1-2/m)} \|f\|_{2u}^{2u/m}.
 \end{aligned}
$$
对含 $H$ 的那项使用假设，最后用 $\|h\|_u\le\|g\|_p^q$，得 (1)。上述方法并未对给定 $D$ 的条件密度矩取上确界，也不把 $\mathbf1_H$ 的小概率直接当作 $L^u$ 算子小量。
