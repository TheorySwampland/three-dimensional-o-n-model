# 带边界酉的两副本交换及低能下界

**研究推导，待复核。** 在三维零场 XY 的 $\beta_\chi$ 真自由平面上，取固定四个严格嵌套的有界开坐标矩形
$$
                   A_0\Subset A\Subset W\Subset W_0 .
$$
按格距 $1/R$ 取点，$C=W\setminus A$，$B=W^c$。用 $H$ 表原格能量，$P_l=\mathbf1_{\{H\le l\}}$。在两个物理副本上用 $H^{(2)}=H\otimes1+1\otimes H$ 及谱投影 $P_l^{(2)}$，$S_A$ 表示交换两份 $A$ 因子的真实酉。允许在两份 $C$ 上加一份任意酉 $U$，记
$$
                  L_U=S_A U .
$$
以下证明可使低能重叠的负对数严格次线性。低转移滤波后仍有此下界，且保留对内侧所有量子读数的带内交换。

## 低能向量的一次修正

取 $0<\mu<1$ 为[立方压强严格幂次给出的核指数](../modular/toeplitz.md#次指数的幂次)。对任意固定 $l>0$ 和任一 $P_l$ 中的单位向量 $\psi$，可带任意参考 $Z$，有
$$
        \boxed{\quad
            \sup_U |\langle\psi^{\otimes2}, L_U\psi^{\otimes2}\rangle|
                                        \ge e^{-c_l R^\mu} .
          \quad}                                                       \tag{1}
$$
$U$ 不作用于参考。这里的两份向量完全相同，包括各自携带的参考。对任意两个不同输入没有在 (1) 中给出同一断言。

记 $\rho=\operatorname{Tr}_C|\psi\rangle\langle\psi|$，在 $ABZ$ 上。由[任意嵌套矩形的联合核性](rectangle.md#结论)，对 $A$ 上的变量有正规映射
$Q X=\sum_{i=1}^r\omega_i(X)X_i$，
使 $r\le e^{c_l R^\mu},\ \|\omega_i\|_1\le1,\ \|X_i\|\le2$，且
$$
     \left\|\rho-\sum_i \omega_i\otimes \tau_i\right\|_1\le e^{-R},
        \qquad
     \tau_i(Y)=\langle\psi,X_iY\psi\rangle,\quad
                                Y\in\mathcal B(B Z).
$$
泛函与密度同记。可把 $X_i,\omega_i$ 各拆成实虚自伴部分，或对总和取厄米部。因 $\tau_i$ 的两部分都夹在 $\pm2\rho_{BZ}$ 之间，有 $A$ 上的态 $\omega$ 和正迹类 $D$ 满足
$$
       0\le \rho\le N\,\omega\otimes\rho_{BZ}+D,\qquad
               N\le e^{c_l'R^\mu},\qquad \operatorname{Tr}D\le e^{-R}.
$$
可取 $\omega$ 与所有系数厄米成分的迹类绝对值之和成比例。写 $\theta=\omega\otimes\rho_{BZ}$。由平方根的算子单调性及[平方根迹估计](../action/recovery.md#同时搬动一组向量)，
$$
    1\le\operatorname{Tr}\sqrt\rho\sqrt{N\theta+D}
        \le\sqrt N\,\operatorname{Tr}\sqrt\rho\sqrt\theta+e^{-R/2}.    \tag{2}
$$

将 $\sqrt\rho$ 向量化为 $AA'\,|\,BZ(BZ)'$ 的单位向量。其最大 Schmidt 系数至少为 $\operatorname{Tr}\sqrt\rho\sqrt\theta$，因为 $\sqrt\theta$ 是一份乘积单位向量。故其 $AA'$ 边缘的纯度至少为 $N^{-2}(1-e^{-R/2})^4$。纯度即两份此向量间交换 $AA'$ 的期望。这是 $\rho^{\otimes2}$ 与 $S_A\rho^{\otimes2}S_A$ 的两份具体纯化的内积，所以不超过二者保真度。后者恰为 (1) 左边，因为 $\psi^{\otimes2}$ 是用两份 $C$ 作纯化的同一态，$S_A$ 只作用在未迹去的一侧。无限维时纯化上的酉上确界由迹类极分解和有限秩逼近得到，不需要延伸某个指定部分等距到整个空间的酉。由此得 (1)。

## 一列共同的低能算子

取 $\mu<\nu<1$。固定小 $b>0$，取实偶 Gevrey 阶 $1/\nu$ 频率窗 $f$，支在 $(-b,b)$，在 $[-b/3,b/3]$ 为一。令
$$
        V_U=\int\check f(t)e^{itH^{(2)}} L_U e^{-itH^{(2)}}\,dt .
$$
在 $P_l^{(2)}$ 的输入上，输出能量至多 $l+b$，且 $\|V_U\|\le\|\check f\|_1$。对单副本辅助向量 $\xi\in P_l\mathcal H$，允许它还带参考，置
$$
                      W_{U,\xi}\eta=V_U(\eta\otimes\xi).
$$
若 $2l<b/3$，则对每一份 $P_l$ 内的密度矩阵 $\tau$，有
$$
       \sup_{U,\xi}\operatorname{Tr}\tau W_{U,\xi}^*W_{U,\xi}
                                            \ge e^{-cR^\mu}.          \tag{3}
$$
确实在 (1) 令 $\psi$ 为 $\tau$ 的纯化，取 $\xi=\psi$。两个副本带各自参考，总物理能量不超过 $2l$，因而该矩阵元在滤波前后完全相同。用其模平方下界即可。也可将 $\xi$ 限到不带参考的纯态，因为目标关于它的物理密度矩阵仿射。

故在 $P_l$ 上，诸 $W_{U,\xi}^*W_{U,\xi}$ 压缩的超弱闭凸包内有
$$
                              M\ge e^{-cR^\mu}P_l.                    \tag{4}
$$
这是该凸包的超弱紧性和对所有正规态的 (3) 所给的分离结论。任一给定有限输入表上可只取有限凸组合达到一半下界。这里的共同性针对一列带权的线性算子，不要求只用一份 $U$。

## 低频交换

给定 $\mu<\sigma<\nu<1$，取 $b$ 及 $a$ 充分小而 $2l<b/3,\ 2l+b<a$。对 $X$ 支在 $A_0$，允许带独立辅助，记 $X^{(j)}$ 为它在第 $j$ 份上的作用。则
$$
 \boxed{\quad
    \left\|P_a^{(2)}\left(V_U X^{(1)}- X^{(2)}V_U\right)
                                           P_a^{(2)}\right\|
                          \le C e^{-cR^\sigma}\|X\| .
 \quad}                                                              \tag{5}
$$
交换两个标号亦然。对 $X$ 支在 $W_0^c$ 时不交换标号，即得单份原位置的压缩对易式。

先将 $X$ 取一份单副本的原格频率窗 $g$，Gevrey 阶 $1/\nu$，支撑充分窄而在 $[-a-b,a+b]$ 为一。由于 $V_U$ 的转移范围 $b$，(5) 两个有序积里将 $X$ 换为 $X_g$ 不改投影间的值。先定 $g$ 的宽度再相应减小 $a,b$。对 $|t|\le c_0 R$，将 $\alpha_{-t}(X_g)$ 在一个固定原格低能带的输入上连同伴随用 $A$ 内的实际算子实现到 $O(e^{-c R^\sigma})$。这由[时间平移酉 (2)](../modular/flow.md#结论)和[低转移的实格点代表](separate.md#低转移算子的局部代表)得到。也可直接在 [式 (2)](separate.md#低转移算子的局部代表) 的频率窗上乘时间相位，因 $\check g$ 的平移只用掉传播时间窗的一半，故传播及酉扩张证明不变。后者同时适用于 $W_0^c$ 到 $W^c$ 的扩展，允许两侧独立辅助。

对滤波积分中的每个这样的 $t$，先将两个端点都平移，故只需计算
$$
        L_U\,\alpha_{-t}(X_g)^{(1)}
                   -\alpha_{-t}(X_g)^{(2)} L_U
$$
在平移后的低能输入及输出上的矩阵元。第一项可在输入侧使用代表，第二项在输出侧取伴随使用。两份用同一代表，真实的 $L_U$ 对它们恰作交换，因 $U$ 只作用于两份 $C$。对 $W_0^c$ 的代表则逐份严格对易。余下 $|t|>c_0R$ 用 $\check f$ 的 Gevrey 尾即得 (5)，常数不依赖 $U$。对更窄的固定低转移 $X_g$，还可在更小输入带上撤去输出投影，因为 $V_U$ 及 $X_g$ 都有严格的能量转移上界。

例如在两份低能输入上，这给
$$
  P_{2l}^{(2)} V_U^* X^{(1)} V_U P_{2l}^{(2)}
       =P_{2l}^{(2)} V_U^*V_U X^{(2)} P_{2l}^{(2)}
                               +O(e^{-cR^\sigma})\|X\| .              \tag{6}
$$
这里 $V_U^*V_U$ 仍可作用在两个物理副本上。(4) 只下界空测试的压缩，尚不能在 (6) 中对所有正的联合测试将 $V_U^*V_U$ 直接以标量替代。
