# 真角盒与另一侧整张真表的磁屏蔽

**条件推导，待复核。** 三维自由 XY，$\beta_\chi$，假设[非零全格距磁极限 W](../normalization.md)和[标准柱曲率 H](../../os/vector/twist.md)。将[两份反对称张量](wedge.md)接到[保留全格端距单位的取盒界 (5)](../fractal/series.md#保留全格端距单位的取盒界)。这样只须估计一对磁腿的桥概率，得到的结论可在另一端保留全部真角。

## 只要单条普通桥

取关于格点坐标面 $M$ 的反射 $\vartheta$。令 $P\subset Q_R$。$P$ 和报告 $S$ 的支撑均在 $Q_{4R}$，全盒在 $M$ 负侧且与它相距至少 $c R$，盒心到面距离 $O(R)$。$B$ 是正侧包括该面自身的任意真角表。报告按独立于自旋的计划给出一批真角，公开计划。可选其中一部分，记格点集为 $D$。其余部分允许添加同一盒内任意逐点二维等方差白噪声和额外真角，计划仍事先选取，报告有独立私有噪声。设普通复桥在计划平均后满足
$$
           E_{\rm plan}\,\mu_{x,\vartheta y}
               \{\gamma\cap D=\varnothing\}
                       \le e\, G_\infty(x,\vartheta y),
                    \qquad x,y\in P,                                \tag{1}
$$
$G_\infty$ 是全格点积二点。可取一座充分大的对称有限自由盒的上极限，也可直接取全格路径和。两者之间的传递见[短桥估计后的穷竭](../screen/return.md#先末段的分解)。

用 $v_R=\sqrt{R^3\chi_R}$，$\chi_R=\sum_{x\in Q_R}G_\infty(0,x)$。令 $F$ 只用 $P$ 的角表和 $S$，模至多一，固定 $S$ 后逐点弦长代价至多 $a/v_R$。则
$$
 \boxed{\quad
     E\big|E[F\mid S,B]-E[F\mid S]\big|\le C(a^2 e)^{1/6}.
       \quad}                                                       \tag{2}
$$
允许复值，常数放大两倍。在 $P$ 端另给独立标准高斯加线性表 $U=\sum_{i\in P}U_i s_i+N_0$，其中 $\|U_i\|_{\rm op}\le a/v_R$，矩阵可用 $S$ 选择。则
$$
   E\|\mathcal L(U,B\mid S)
        -\mathcal L(U\mid S)\otimes\mathcal L(B\mid S)\|_{\rm TV}
                          \le C(a^2e)^{1/8}.                        \tag{3}
$$
输出维数不计入常数。这里的系数包络适合任意固定有限组磁窗，未把整盒逐点白噪声的自然单位误作此包络。

确实在 $\vartheta Q_{4R}$ 上依镜像规则取独立计划 $T$。对实 $F$ 及其镜像版本 $F'$，由[逐表极值磁窗 (4)](../pin/window.md#真表与后验选择)，
$$
 \begin{aligned}
 E|\operatorname{Cov}(F,F'\mid S,T)|
       &\le \frac{a^2}{2v_R^2}\sum_{x,y\in P}
                 E_{\rm plan}\,\mu_{x,\vartheta y}
                               \{\gamma\cap D=\varnothing\}\\
       &\le C a^2 e .
 \end{aligned}                                                       \tag{4}
$$
第一步保留了 $S$ 这一侧的指定真角，放开其它全部避点限制以及时间折扣。第二步由[正规变化](../normalization.md)给 $G_\infty(x,\vartheta y)\lesssim\chi_R/R^3$。用[整面预测 (1)](wedge.md#结论)得 (2)。对 $U$ 的任意实模一测试，先取私有高斯噪声的期望，逐点弦长代价至多 $\sqrt{2/\pi}\,a/v_R$。两侧噪声独立，故 (4) 仍适用，用[观测版本 (6)](wedge.md#一端是一张任意观测)得 (3)。

## 随机选出的真盒

取[逐带真盒 (5)](../fractal/series.md#保留全格端距单位的取盒界)的一份选盒计划以及该文的 $\eta,\sigma,\lambda_0,\beta$。只用它明确要求的局部命中到时间费用
$$
              \mathscr L(\lfloor R N^{-\eta/4}\rfloor)
                                                \le N^{\eta/32}.
                                                                    \tag{5}
$$
对每个固定 $K>0$，(1) 有 $e=C_K N^{-K}$。因此 (2)、(3) 右边在任何 $a\le N^b$、$b$ 固定时仍比 $N$ 的任意预定负幂小。即使有多份同时读出，也只要其中一份符合 (1)。不须按整张面上的真角点对数取并。

也可用[无放回取片](../fractal/mesh.md#无放回取片)的计划，直接读入选核心的全部真角。固定小 $\delta>0$，取 $k\ge N^{D_2+\delta}$，$s=\lfloor R/N\rfloor$，此处 $D_2=3-\tau$ 为真二荷指数。取 $\eta<\delta/8$ 且 (5) 成立。按[过渡带下尾 (3)](../fractal/series.md#每撤去一条带付固定折扣)第一行，在任意固定 $K$ 下除去质量 $C_K N^{-K}G_\infty(x,\vartheta y)$，路在中间厚壳上的实际时间至少为 $N^{-\eta}\Gamma_R$。由[全端距上占据 (1)](../amplitude/occupation.md#允许重访)，对边长 $40s$ 的预定分格中每格，除去同量级例外都有时间至多 $N^\eta\Gamma_s$ 乘固定常数。这里阶数取足够大但固定，取并只需 $O(N^3)$ 格，允许整张网格再独立随机平移。由[真二荷比例](../pole/exponent.md#结论)有 $\Gamma_R/\Gamma_s\gtrsim_\eta N^{\tau-\eta}$，故上述路至少碰到 $c N^{\tau-3\eta}$ 格。按所引取片的格子模三分组和独立候选计数，漏读概率至多
$$
                       \exp(-c k N^{-D_2-3\eta}).
$$
因而 (1)–(3) 的结论相同。该计划在同一格网内仍有逐格独立的候选点，只有最后取片不放回。

(5) 是这里唯一使用的小盒命中损失要求。用已给的对数代价足以处理 $N\ge (\log(2+R))^{C_\eta}$。若能在该接触比较得到统一常数，以上就允许每个充分大的 $N$ **先送 $R$，再送 $N$**。本页没有从两端的反射比较证明该接触常数，也没有把 (3) 的 $U$ 换成任意真角表。
