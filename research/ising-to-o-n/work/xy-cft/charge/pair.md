# 多张时间缝的共同高斯分量

**条件推导，待复核。** 取[时间协方差](clock.md)中的三维临界自由 XY。固定有限张时间缝 $t_i=t_i(R)$，其两两距离均[可用](clock.md#多个可同时使用的距离)。允许时间缝依赖 $R$，彼此有界距离、相同或相距超过 $R$ 都可以。记
$$
    X_t(f)=Q_t(f)/\sqrt{M_R},\qquad
    \rho_d=M_{\min(d,R)}/M_R,\qquad V(f,g)=\int\nabla f\cdot\nabla g .
$$
任意固定的实光滑紧支测试 $f_i$ 满足
$$
 \boxed{\quad
   \mathbb E\exp\left(\mathrm i\sum_i X_{t_i}(f_i)\right)
   =\exp\left(-\tfrac12\sum_{i,j}
        (1-\rho_{|t_i-t_j|})V(f_i,f_j)\right)+o(1).
 \quad}                                                              \tag{1}
$$
沿各 $\rho$ 有极限的任意子列有联合高斯收敛及二阶矩收敛，若标准柱曲率的前缀和为线性量级，则还可取一切固定阶矩。各时间的共同方差与独立方差由**同一张缝**上的二点给出。

## 厚度较小的内盒

取间距 $d\to\infty$ 的两张缝 $t,t'$，取 $k$ 为 $\min(d,R)$ 的二进指数，$m=2^{k-b_k}$，允许如[可用距离](clock.md#多个可同时使用的距离)取相差有界档的原指数。按[单缝条件化](central.md#结论)在各缝铺边长 $m$ 的立方盒。给定所有这些盒的内边以外的整数流 $\mathcal E$ 后，各盒内部条件独立。特别若其余时间缝距这两张都至少为 $d$，它们的流表均已知。取覆盖所有所用测试的盒。令 $Y_t(f)=\mathbb E[X_t(f)\mid\mathcal E]$，$t'$ 处同理。则有
$$
 \begin{aligned}
      \|Y_t(f)-Y_{t'}(f)\|_2&=o(1),\\
      \mathbb E\!\left[e^{\mathrm i X_t(f)}\mid\mathcal E\right]
                 &=\exp\!\left(\mathrm i Y_t(f)-\tfrac12\rho_d V(f,f)\right)
                                                         +o_{L^1}(1).
 \end{aligned}                                                       \tag{2}
$$
第二行亦用于 $t'$。这两行不要求 $\rho_d$ 与零或一有正距离。

证明时对每张缝的各个盒应用[自由线性权 (6)](central.md#从内支撑窗读自由盒中的线性权)及[指定荷下界](domination.md#模长协方差及整值读数)，得确定界
$$
       A_t(f)=\operatorname{Var}(X_t(f)\mid\mathcal E)
                    \ge \rho_d V(f,f)-o(1).
$$
这里用于线性权下界的尺度是 $2^k$，因此每盒的自由方差系数至少是 $M_{2^k}-o(M_{2^k})=M_R(\rho_d-o(1))$。取梯度和 Riemann 和的尺度仍为 $R$。具体地，在曲率有界情形，除以 $M_R$ 后各盒的 Taylor 余项方差之和至多 $C_f (m/R)^2(1+k)/M_R$。给定外流并逐盒中心化后，各盒四阶矩之和的期望至多 $C_f (m/R)^2(1+k)^2/M_R^2$，均用[光滑延拓](central.md#给出外流后的全部局部误差)。前缀情形把上界中的 $1+k$ 换为 $\Theta(N)$，自由线性权用[前缀内估计](prefix.md#去掉的尺度)，两处误差仍为 $o(1)$。

另一方面按条件独立和[时间协方差 (4)](clock.md#多个可同时使用的距离)，
$$
 \begin{aligned}
     2\rho_d V(f,f)+o(1)
        &=\mathbb E |X_t(f)-X_{t'}(f)|^2\\
        &=\mathbb E[A_t(f)+A_{t'}(f)]+\|Y_t(f)-Y_{t'}(f)\|_2^2 .
 \end{aligned}
$$
两处条件方差下界正好耗尽差的方差，故第一行 (2) 成立，且 $A_t(f)-\rho_d V(f,f)$ 在 $L^1$ 趋零。逐盒条件中心极限的三阶余项由上述四阶矩和及 Cauchy 控制，得 (2) 第二行。

特别地，沿 $\rho_d\to r$ 的子列，$Y_t$ 在有限张测试上收敛到协方差 $(1-r)V$ 的高斯场。确实在 (2) 中取期望，再除以非零的高斯因子，用[单缝极限](central.md)或其[前缀版](prefix.md)即可。给出 $\mathcal E$ 后剩下的两份误差渐近为相互独立且与该共同分量独立的高斯场，各自协方差为 $rV$。这也给差 $X_t-X_{t'}$ 对 $\mathcal E$ 的条件中心极限。

## 逐次合并最近两张

在 (1) 左端选择最近的两张 $t_i,t_j$，记 $d=|t_i-t_j|$，其余各张对指数的贡献写作 $B$。由 (2) 在 $t_i$ 处分别用 $f_i$ 和 $f_i+f_j$，在 $t_j$ 处用 $f_j$，有
$$
  \mathbb E e^{\mathrm i(X_{t_i}(f_i)+X_{t_j}(f_j)+B)}
     = e^{\rho_d V(f_i,f_j)}
              \mathbb E e^{\mathrm i(X_{t_i}(f_i+f_j)+B)}+o(1).
                                                                        \tag{3}
$$
事实上条件独立时把两个 $Y$ 都放在 $t_i$ 处只付 $o(1)$，比较两边的确定方差即得。若 $d$ 有界，直接由相邻缝守恒及 $\rho_d=o(1)$ 得 (3)。对震荡的距离可分子列应用。

对每张余下时间缝，其到 $t_i,t_j$ 的距离相差至多一倍，故两处 $\rho$ 之差是 $o(1)$。于是 (1) 右端也满足 (3)。归纳至单张缝，完成证明。二阶矩用[时间协方差](clock.md)，前缀线性时的高阶矩用[单缝指数矩](prefix.md#前缀内估计)及 Hölder。
