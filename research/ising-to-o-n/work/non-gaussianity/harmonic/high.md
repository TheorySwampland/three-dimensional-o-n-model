# 总精度增大时的共同半径

**研究推导，待复核。** [全阶条件矩列](weighted.md)的半径可以在总精度增加时保持不动，条件是每个方向都至少读到同阶精度。给出包括[两层后验](coupled.md)的统一上界。这里不用 W，也没有把固定精度时的收敛推广到任意增长速度。

## 结论

沿用[匹配报告的精度依赖](intensity.md)的三维零场最近邻单位球面、固定有限整数 $N\ge3$、偶周期磁化率端点的指定热力学极限及 $3/2<\rho<2$ 宽二荷纪录。允许预给距盒至少 $bR$ 的真面及外半空间，写 $b_0=b^{-\rho}$，无预给时 $b_0=0$。考虑有限步自适应报告 $\mathcal F$，其实际总精度满足
$$
                  0\preceq\Theta\preceq TI,\qquad T\ge1 .
$$
$T$ 可随格距增大。$U$ 是原始磁信号，$A$ 是它的无条件协方差。$m,H$ 为按同一历史用先验 $\mathcal N(0,A)$ 计算的后验均值及协方差。参考先验与预给真面独立。写 $X=U-m$。置
$$
        h=1+T\|H\|_{\rm op},\quad B=T^\rho+b_0,\quad
        V_D(X)=X^{\mathsf T}D X-\operatorname{tr}(DH).
$$
对任意固定 $1\le p<\infty$，存在独立于 $T$ 的 $d,r>0$，使
$$
 \begin{gathered}
      \Psi(X)=v^{\mathsf T}X+a V_A(X)+a' V_H(X)+V_D(X),\qquad
            \sqrt h\,\|v\|+h(|a|+|a'|+\|D\|_{\rm HS})\le d ,\\
      C_k=\mathbb E_P[e^{\Psi(X)}{:}X^{\otimes k}{:}_H\mid\mathcal F],
      \qquad
      \boxed{\quad
            \mathbb E_P\left(\sum_{k\ge0}\frac{(r/h)^k}{k!}
                         \|C_k\|_{\rm HS}^2\right)^{p/2}
                                \le e^{C_p B}.
          \quad}                                                    \tag{1}
 \end{gathered}
$$
$P$ 是真实律，参数可由记录选择，允许复数。给定历史取两份真实后验，$X_1,X_2$ 都减去 $m$。对 $Q=tI+L$，有独立于 $T$ 的 $\delta>0$ 使
$$
   \boxed{\quad
     \mathbb E_P\sup_{|t|+\|L\|_{S_3}\le\delta/h}
         \left|\det(I-HQH Q^{\mathsf T})^{1/2}
                    \mathbb E_P[e^{X_1^{\mathsf T}Q X_2}\mid\mathcal F]
         \right|^p\le e^{C_p B}.
     \quad}                                                         \tag{2}
$$
常数只依赖 $p$ 和原来的固定参数。特别当 $\Theta\succeq\kappa TI$，$0<\kappa\le1$ 固定，或更一般地 $H\preceq I/(\kappa T)$ 时，$h\le1+\kappa^{-1}$，两式的半径可同时取固定正数。

## 再读同阶精度

记匹配高斯律为 $Q_0$。在原试验后读出 $Y=U+Z/\sqrt T$，噪声独立。在 $Q_0$ 下
$$
      Y-m\mid\mathcal F\ \sim\ \mathcal N(0,H+I/T),
                    \qquad H+I/T\preceq h I/T.
$$
由[匹配正矩 (1)](intensity.md#结论)，原试验和含新读数的试验均有如下换律界。对任一记录函数 $J$，
$$
              \mathbb E_P |J|\le e^{C B}
                       \|J\|_{L^{q}(Q_0)},\qquad q=1+C_1 T,        \tag{3}
$$
取充分大的固定 $C_1$。给定记录的单位向量 $w$ 和二范数至多一的矩阵 $D$，用 $Y-m$ 的线性式及按 $H+I/T$ 扣均值的二次式估计 $w^{\mathsf T}X,V_D(X)$。在参考律下 $(Y-m)/\sqrt h$ 的条件协方差算子范数至多 $1/T$，故取足够小的固定 $c>0$，用 (3) 和对新噪声的 Jensen 得
$$
      \mathbb E_P\big(e^{c|w^{\mathsf T}X|^2/h}
                   +e^{c|V_D(X)|/h}\big)\le e^{C B}.           \tag{4}
$$

## 两个可能有大二范数的核

写 $H_T=A(I+TA)^{-1}$，$F=A-H_T$。有
$$
       0\preceq A-H\preceq F\preceq A,\qquad
                \operatorname{tr}F^2\le\operatorname{tr}(F A)
                                 \le T\operatorname{tr} A^3\le C T .
$$
把 $D$ 换成 $F$ 或记录可测的 $A-H$，(4) 的二次式上界仍成立。事实上算子范数有界使指数系数仍可固定，(3) 右边的对数除原有费用外至多再付 $C q \|D\|_{\rm HS}^2/T^2\lesssim1$。故也有
$$
               \mathbb E_P e^{c X^{\mathsf T}F X/h}\le e^{C B}.
$$
原始信号有 $\mathbb E_P e^{c U^{\mathsf T}F U}\le e^{C T}$。用一份精度一的报告按[有界算子范数的二次式](envelope.md#从小核到固定秩)中的 (6) 比较。高斯积分的对数在固定小系数下只付 $C\|F\|_{\rm HS}^2$，再补回 $\operatorname{tr}(FA)$ 即可。由 $m=U-X$ 也就控制了 $m^{\mathsf T}F m/h$。

对 $m^{\mathsf T}H_T m$，先在参考律下补足总精度至 $TI$。其最终均值 $m_T$ 在参考下为协方差 $F$ 的中心高斯，给定原记录的条件均值是 $m$。由 Jensen 可用 $m_T$ 上界 $\mathbb E_{Q_0}\exp(c q m^{\mathsf T} H_T m)$。因 $H_T\preceq I/T$，固定小 $c$ 即可用高斯积分，取 $1/q$ 次幂后只付 $\exp(C\operatorname{tr}(H_T F))\le e^{C T}$。用 (3) 并合并上段得
$$
                    \mathbb E_P e^{c m^{\mathsf T} A m/h}
                                           \le e^{C B}.
$$
又 $\|A m\|^2\le C m^{\mathsf T}A m$，故取 (4) 中的单位方向为 $A m$ 的方向，得到 $m^{\mathsf T} A X/h$ 的同一小指数矩上界。

现在代入
$$
          V_A(X)=U^{\mathsf T}A U-\operatorname{tr}A^2
                -2m^{\mathsf T}A X-m^{\mathsf T}A m
                                +\operatorname{tr}(A(A-H)).
$$
右侧首两项合用[原图磁二次权 (4)](weighted.md#初图磁核的短距部分)，最后一项至多 $CT$。再用 $V_H=V_A-V_{A-H}$，所以对足够小且独立于 $T$ 的 $d$，全部允许的附加权都有 $\mathbb E_P e^{2p|\Psi|}\le e^{C_p B}$。需要更高固定阶时再将 $d$ 缩小即可。

## 读数阶数的费用

对任一记录可测的单位 $k$ 阶张量 $W$，令
$$
            J_k=h^{-k/2}\left\langle W,{:}(Y-m)^{\otimes k}{:}_{H+I/T}
                                                  \right\rangle .
$$
由条件高斯超收缩，参考律下的 $L^{2pq}$ 范数至多
$$
                    \left(\frac{C p q}T\right)^{k/2}
                                                  \sqrt{k!}.
$$
此处 $q/T$ 一致有界。用 (3) 于 $|J_k|^{2p}$，按[全阶尾](weighted.md#全阶尾)取 $C_k$ 自身的共轭方向，将新噪声积去，得
$$
             \left\|\,h^{-k/2}\|C_k\|_{\rm HS}\,\right\|_{L^p(P)}
                                \le e^{C_p B} C_p^k\sqrt{k!}.
$$
先将 $p$ 提至至少二再求和即得 (1)。

最后在[纯跨层收缩 (3)](coupled.md#改成纯跨层的-wick-收缩)中取 $Q=tI+L$，按该文记要恢复的两个同层矩阵为 $F_i$。这次保留 $t^2 H$ 作为附加二次权，直接有
$$
                  \|F_i-t^2 H\|_{\rm HS}\le C\delta^2/h^2 .
$$
因为每个余项都至少含一份 $H$ 和一份三范数扰动，或至少含两份 $H$，而 $\|H\|_{S_3}\le\|A\|_{S_3}$。因此该文的高斯分母仍一致离零，纯跨层收缩阵的算子范数至多 $C\delta/h$。取 $C\delta<r/2$，(1) 取 $2p$ 阶即得 (2)。

## 按方向取半径

后验剩余方差只在部分方向较大时，(1)–(2) 还可改为各向不同的代价。在每份历史处置
$$
       J=(I+TH)^{-1/2},\qquad \widehat X=J X,\qquad
                     \widehat H=J H J .
$$
则 (1)–(2) 中同时把 $X,H$ 换成 $\widehat X,\widehat H$，把 $h$ 换成一，取 $a=0$，其余结论不变。特别对原来两份 $X$ 可取
$$
                      Q=J(tI+L)J,\qquad |t|+\|L\|_{S_3}\le\delta
$$
并用原协方差 $H$ 计算行列式，因 $\det(I-BC)=\det(I-CB)$。这里无需参考后验协方差在每个方向都降到 $1/T$。

事实上 $J(Y-m)$ 在参考下给定历史的协方差恰为 $I/T$。上述读数证明直接控制了变换后的线性项、二范数有界的二次项及各阶 Wick 张量。剩下的磁二次权为
$$
     \widehat X^{\mathsf T}\widehat H\widehat X
                          -\operatorname{tr}\widehat H^2
             =V_M(X),\qquad M=H(I+TH)^{-2}.
$$
用到两条确定性序关系
$$
             M\preceq H_T,\qquad 0\preceq A-M\preceq 9 F .         \tag{5}
$$
第一条因 $M\preceq H(I+TH)^{-1}$ 及右边作为 $H$ 的函数保序。第二条令 $E=H-H_T$，有 $0\preceq E\preceq F$，故
$$
 \begin{aligned}
 H-M&\preceq 2T H(I+TH)^{-1}H\\
    &\preceq 4T H_T^2+4T E(I+TE)^{-1}E\preceq 8F .
 \end{aligned}
$$
第二行把 $H=H_T+E$ 两项各付二，分别用 $(I+TH)^{-1}\preceq I$ 及 $(I+TH)^{-1}\preceq(I+TE)^{-1}$，再用 $TH_T^2\preceq F$。这不要求 $A,H$ 可交换。

由 (5) 得
$$
 \begin{aligned}
 |V_M(X)|\le {}&
       |U^{\mathsf T}A U-\operatorname{tr} A^2|
        +9 U^{\mathsf T}F U+10\operatorname{tr}(A F)\\
       &+m^{\mathsf T}H_T m+2|m^{\mathsf T} M X| .
 \end{aligned}
$$
迹差用 $\operatorname{tr} A^2-\operatorname{tr}(MH)
=\operatorname{tr}(A(A-H))+\operatorname{tr}((A-M)H)$。前三项按前文原始信号的界，第四项直接由补足总精度的证明及 (3) 得不除 $h$ 的小指数矩。最后一项按
$$
               \|J^{-1}M m\|^2\le C m^{\mathsf T}M m
                                        \le C m^{\mathsf T}H_T m
$$
取 $\widehat X$ 的单位方向读数即可，首式由 $M(I+TH)\preceq A$。故 $\mathbb E_P e^{c|V_M(X)|}\le e^{CB}$。以 $\widehat H$ 取代 $H$ 的纯跨层合成仍可原样使用，因为 $\|\widehat H\|_{S_3}\le\|A\|_{S_3}$，所需的附加磁二次权只有刚估计的一种。

## 按实际精度停止

以上两种半径都可逐历史用 $T=1\vee\|\Theta\|_{\rm op}$，不要求提前知道上界。此时把两式左侧期望中的被积函数记为 $Z$，有
$$
               \mathbb E_P\left[e^{-C_p(T^\rho+b_0)} Z\right]\le C_p .
$$
仍取几乎处处有限步的报告。按 $T=1$ 和 $u/2<T\le u$，$u=2^j,\ j\ge1$ 分组。每组都先在将要超过 $uI$ 的第一步前停止，并加一个确定性步数截止。只对原来已在截止前结束且落入本组的历史计算 $Z$，故未改这些历史的后验。对 $T=1$ 取 $u=1$。

在本组用 (3) 的 $q=1+C_1 u$，新读数仍用记录选择的精度 $T$，总精度至多 $2uI$，$q/T$ 一致有界。所有按条件高斯读数的估计可在组内带指示函数使用。涉及原始信号的估计以确定阵 $F_u=A-H_u$ 代替 $F$ 作上界，因 $F\preceq F_u$。补足总精度时补至 $uI$，用 $H_T\preceq 2H_u$ 给 $m^{\mathsf T}H_Tm$ 作上界。其余逐历史的矩阵比较保留原 $T$。故这一组对未加权期望的贡献至多 $\exp(C'_p(u^\rho+b_0))$。去掉步数截止，再取足够大的 $C_p$ 即可求和。
