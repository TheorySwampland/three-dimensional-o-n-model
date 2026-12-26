# 在反向导数很大的路径上截断形式

**条件推导，待复核。** [双侧有限表](../exit/assemble.md#定位混合形式)实际所需的原函数只须在微分后有幂次增益，因而[输运有限矩](transport.md#条件与结论)可以改成匹配路径上的例外概率。以下给带余项的弱形式估计及其与四次递降的参数衔接。尚未从临界 XY 导出所需的例外概率。

## 一次截断

用[后验与输运](transport.md#正向运动与后验)的 $p_t,F_t,C_t$，$T=Kn$。若采用[宽报告估计 (4)](broad.md#同一输运上的指数积分)，取 $T_1=\min(T,A t_0)$，其中 $A$ 按下面所需阶数选定，不用宽报告时直接取 $T_1=T$。给定 $1<q<p<\infty$，$\delta=1/q-1/p$。宽报告估计使用的密度幂矩上界可取 $n$ 的固定幂，$A$ 只须足够使其反向一至五阶外幂的 $8/\delta$ 阶矩为多项式。置
$$
     I(y)=\int_1^{T_1}\|C_t(F_t(y))\|_{\rm op}\frac{dt}{t^2},
             \qquad r(b)=\mu\{I>b\}.
$$
则对 $1\le j\le4$、$b\ge1$ 及任意 $\omega\in\mathscr P^j$，有局部 $(j-1)$ 形式 $\eta\in\mathscr P^{j-1}$，满足
$$
 \boxed{\begin{split}
       \|\eta\|_{L^q(\mu)}
           &\le C n^C e^{(j+1)b/2}\|\omega\|_{L^p(\mu)}+\tau,\\
       \|\omega-d\eta\|_{L^q(\mu)}
           &\le C n^C e^{(j+1)b/2}
              \left(\|d\omega\|_{L^p(\mu)}
                      +r(b)^{\delta/2}\|\omega\|_{L^p(\mu)}\right)+\tau .
 \end{split}}                                                      \tag{1}
$$
$\tau>0$ 任意，$C$ 可随 $p,q$ 和固定的宽报告参数变化，不依 $b,n,\omega$。这里的 $\mu$ 始终是原表的真实边缘。

先证明 $I$ 局部 Lipschitz，且
$$
                 \|\nabla I\|_{L^u(\mu)}\le C_u n^C
                                      \qquad (u<\infty).             \tag{2}
$$
由[匹配热流](transport.md#条件与结论)，$\|DF_t\|\le\sqrt t$。原点开始的特征线也只付多项式。确实由[后验残差矩界](transport.md#正向运动与后验)，速度在原点模长至多 $C(\sqrt n+\sqrt t)/t$，任意点与原点的速度差沿径向的分量至多 $|y|/(2t)$。故对 $1\le t\le T$ 有 $|F_t(y)|\le C n^C(1+|y|)$。微分后验协方差得到给定报告的中心三阶矩除以 $t$，从而其算子导数范数至多 $C(|y|+\sqrt n+\sqrt t)^3/t$。算子范数本身是矩阵上的 Lipschitz 函数。合成积分即得 (2)，只需 $Y_1$ 的固定阶矩。

选标量 $0\le\chi\le1$，等于一于 $I\le b$，等于零于 $I\ge b+1$，在中间带 Lipschitz 过渡，$|\nabla\chi|\le 2|\nabla I|$。置 $1/h=1/p+3\delta/4$。在 $\chi\omega$ 和 $d(\chi\omega)$ 的支撑上，[反向外幂估计 (6)](transport.md#正向运动与后验)对 $[1,T_1]$ 至多付 $C e^{(j+1)b/2}$。在后半段对 $8/\delta$ 阶矩用 Hölder。于是对 $G=F_T^{-1}$，
$$
 \begin{aligned}
   \|G^*(\chi\omega)\|_{L^h(\mu_T)}
       &\le C n^C e^{(j+1)b/2}\|\omega\|_{L^p(\mu)},\\
   \|G^*d(\chi\omega)\|_{L^h(\mu_T)}
       &\le C n^C e^{(j+1)b/2}
            \left(\|d\omega\|_{L^p(\mu)}
                       +r(b)^{\delta/2}\|\omega\|_{L^p(\mu)}\right).
 \end{aligned}
$$
导数落在 $\chi$ 上时，(2) 用 $8/\delta$ 阶矩，余下的 $1/h-1/p-2\delta/8=\delta/2$ 正用于例外概率。用[末端高斯同伦](transport.md#宽高斯和旋转同伦)及[拉回](transport.md#拉回)，取其中的 $K$ 足够支付 $h$ 到 $q$ 的损失。最后以 $\|(1-\chi)\omega\|_q\le r(b)^\delta\|\omega\|_p$ 补回原形式。Lipschitz 截断可在弱外微分下直接用，最后同一图范数磨光，即得 (1)。

## 四级交叠

采用[双侧有限表](../exit/assemble.md#输入与结论)的全部前提，惟将交叠边缘上的加权微分形式不等式改成以下尾条件。仍写 $h$ 为格胞宽度，每份交叠表坐标数 $n\le C h^3$。对各表各自的 $I$，假设有无界的一列整数 $A$ 和相应常数 $B_A\ge1$，使
$$
               \frac{B_A}A\longrightarrow0,\qquad
     \boxed{\quad
           \Pr\{I>B_A\log(2h)\}\le C_A h^{-A}.
           \quad}                                                  \tag{3}
$$
所需一致性只在[交叠区域](../exit/form.md#交叠区域)内的实际几何和所选比对场族上。也可选一个共同的充分大 $A$ 及相应有限上界，按下文各不等式直接检验。若一个固定 $B$ 已使尾部比任意幂快，则当然可以。该条件对例外路径上反向导数的大小没有任何限制。

固定所需的最终指数 $1<r<2$，选
$$
            2=p_4>p_3>p_2>p_1>p_0>r
$$
和 $\delta_*=\min_{1\le j\le4}(1/p_{j-1}-1/p_j)>0$。在[逐阶降低](../exit/form.md#逐阶降低)的第 $j$ 步对 $Z_j$ 用 (1)，$p=p_j,q=p_{j-1}$。若选择宽报告缩短路径，用共同的最大阶和常数。记局部形式二阶范数的原始上界为 $A_0$，微分相容误差为 $E$，全表误差为 $E_{\rm all}$，$b=B_A\log(2h)$。令
$$
       B_*=C h^{C+C B_A},\qquad \lambda=C_A' h^{-A\delta_*/2}.
$$
这里 $C$ 在选 $A$ 之前即可固定，可以把只依赖 $A$ 的常数另提到外边。对局部原函数范数 $L_j$ 和微分后余量 $R_j$ 分别取第 $j$ 步输出的 $p_{j-1}$ 阶最大值。用 $(J+1)$ 记交叠相邻数的固定上界，则
$$
 \begin{aligned}
   L_j&\le B_*(A_0+(J+1)L_{j+1})+\tau,\\
   R_j&\le B_*(E+(J+1)R_{j+1}
                 +\lambda(A_0+(J+1)L_{j+1}))+\tau .
 \end{aligned}
$$
这是因为 $d Z_j=d\omega_j-\partial\omega_{j+1}+\partial R_{j+1}$，右边最后一项的范数正可用上一层输出。由 $L_5=R_5=0$ 逐式代入，最终每一局部势范数至多 $C B_*^8(A_0+\tau)$，各余量至多
$$
                            C B_*^8(E+\lambda A_0+\tau)
$$
（取 $h$ 充分大使 $\lambda\le1$）。再加总表的 $E_{\rm all}$ 和计数因子，最后标量层取 $p_0$ 到 $r$。只比[原来的估计 (5)](../exit/form.md#交叠区域)多出 $\lambda A_0$。

写 $D=\epsilon^{K_0}$，$h\asymp \epsilon^{-4\kappa}$，这里 $K_0$ 是有限表定理的幂次，与热流终点无关。先按该定理固定 $K_0$、再生阶、短盒权及最终的 $r$，才选择 $A$。取
$$
                  \kappa\asymp\frac{2K_0}{A\delta_*}
$$
并可在固定小倍数范围内略增。则 $h^{-A\delta_*/2}\lesssim D^3$，而 $\kappa(1+B_A)$ 可任意小。由[局部形式 (3)](../exit/assemble.md#定位混合形式)，$\lambda A_0$ 已比原 $D^{3/2}$ 的误差小。$B_*^8$ 仍只消耗任意小的 $\epsilon$ 逆幂。于是[双侧有限表的两项结论](../exit/assemble.md#输入与结论)均保留。这里没有把 (3) 的例外概率用于一个仅按二阶控制、无任何小量的全表函数；只在四次局部降低上使用。
