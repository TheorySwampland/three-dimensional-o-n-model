# 各条开迹的宏观占据独立于同层余圈

**条件定理，研究推导待复核。** 用[各条开迹分别加势](../separated/independent.md)的有限图列、无接触条件 (1) 及四点 Wick 假设。初态零背景、半径一，支撑点集有 $n$ 点，以 $X$ 计单点行和。给支撑点 $x$ 指定紧度量空间 $D$ 内的位置 $z_x$。任一路径或圈 $a$ 的占据正测度记为
$$
                    L_a=X^{-1}\sum_x T_x(a)\delta_{z_x} .
$$
只读支撑点上的绝对时间。初始真空中同一 $\alpha$ 层所有圈的占据组成点过程 $\mathcal M$，不含余量及零占据的圈。用有限正测度空间去掉零测度后的通常模糊拓扑。在[指定 $m$ 条开迹](../separated/batch.md)的有限测度 $\Gamma_m$ 中保留全部无外腿闭圈，记它们的同层点过程为 $\mathcal M^o$。指定连接之前所有源都在第一份，外端各按 $1/\sqrt{nX}$ 计。$m$ 总是固定。

沿任一使单路端点和占据有限测度弱收敛到 $\nu$、初始真空的 $\mathcal M$ 依律趋于 $\mathcal M_\infty$ 的子列，有
$$
     \boxed{\quad
         \big((z_{a_j},z_{b_j},L_j)_{j=1}^m,\mathcal M^o\big)_{\#}\Gamma_m
             \ \Longrightarrow\ \nu^{\otimes m}
                                   \otimes\operatorname{Law}(\mathcal M_\infty).
         \quad}                                                     \tag{1}
$$
符号 $\#$ 指映射的推前。$\nu$ 的 Laplace 变换由[正势预解式](../current/clock.md)给出。这里不需平方无接触。若 $X^{-2}\sum_{x,y}G_{xy}^2$ 有界，由[两时公式](../current/crossing.md#删去大圈以后)有真空质量平方和的期望有界，特别 $\mathcal M$ 紧。三维 $\beta_\chi$ 自由态可取固定大小的定标盒及充分大的有限自由盒，$X=X_R$，二点无接触与四点 Wick 性用于开迹部分。

## 时钟结束后再开一条路

令 $v$ 为支撑上的非负有界表。时钟在 $x$ 取速率 $v_x p_x^2/X$，运行单位时间。相当于[不略去时钟](../current/clock.md)中把势折半。对闭圈点过程 $\mathcal C$，以 $\mathcal C_v$ 表各圈独立按概率
$$
                q_v(L)=1-\exp(-\langle v,L\rangle)
$$
保留的表。格点权不是位置的函数时，上式指先在原格点占据上读出。时钟删除的闭圈恰有此律，在给定实际闭圈后只用独立的提议抽取。抽中余量时仍按原法扣去相应长度，不列入表。

在 $\Gamma_{m-1}$ 的末图按上述时钟删除，单位时间结束时的有向核记 $Xk_1$。记 $g=G/X$，令
$$
              b_v=(I+g\,\operatorname{diag}(v)/2)^{-1}g .
$$
对 $|f|,|h|\le1$，有
$$
                  \frac1n\int |f^{\mathsf T}(k_1-b_v)h|=o(1).       \tag{2}
$$
积分包括前 $m-1$ 条路径和该末图的时钟。说明从已有结果到 (2) 的一步。在[分别加势 (4)–(5)](../separated/independent.md#留下可控的行列)中只在好点 $S$ 取根时，(2) 已得。把该核记 $k^S$，时钟前的核记 $k_0$。坏点集 $A_*$ 在时钟前确定。给定前面记录，可以在只用好点的时钟之后[补做坏点的时钟](../current/clock.md#补上停掉的时钟)。按秩一漂移及同向行、列平方上鞅，逐项有
$$
         0\le k^S-E[k_1\mid\text{补做以前}]
                         \le k^S \operatorname{diag}(v\mathbf1_{A_*}) k^S/2 .
$$
右边全表求和、除以 $n$、积分后至多为常数倍
$$
       \frac1n\int\sum_{x\in A_*}
                    \left((k_0\mathbf1)_x^2+
                           (k_0^{\mathsf T}\mathbf1)_x^2\right)=o(1)
$$
由同一 (4)。对非负 $f,h$，$Z=f^{\mathsf T} k h/n$ 及其平方在补做中为[非负上鞅](ordered.md#任意个同向偶极)，故给定此前记录的差平方均值至多为 $2Z^S(Z^S-E[Z_1\mid\text{补做以前}])$。在 $Z^S$ 有界处用刚得的平均损失，在其余处用一次矩和 $Z^S$ 的一致二阶界，后者由 $k_0$ 的[行平方界](../separated/batch.md#波动和余下缺损)及平方上鞅得到。故两核的该窗相差趋零于一阶。实窗拆正负，得 (2)。

令 $A$ 是前 $m-1$ 条开迹的任意有界读数，$F$ 是时钟选出闭圈表的任意有界读数，绝对值均至多一。按[时间衰减的换序](../separated/erasure.md#删圈与改变初始荷)，
$$
 \begin{aligned}
 &\int A F((\mathcal M^o)_v) f_{a_m} h_{b_m}
                 e^{-\langle v,L_m\rangle}\,d\Gamma_m\\
 &\hspace{1cm}=\int A F((\mathcal M^o)_v)
                          \frac{f^{\mathsf T} k_1 h}n\,d\Gamma_{m-1}\\
 &\hspace{1cm}=\frac{f^{\mathsf T} b_v h}n
                \int A F((\mathcal M^o)_v)\,d\Gamma_{m-1}+o(1).       \tag{3}
 \end{aligned}
$$
各式还对额外抽取积分。两边的 $\mathcal M^o$ 各取所在图中打开指定条数后留下的闭圈。确实在第二行末图的时钟之后新开一条路，把这一条移到时钟以前时，等待因子只多出其占据的指数衰减，原来时钟删去的各圈、时间及记录不变。末步正是 (2)。这里允许 $F$ 看见全部被选闭圈，未看时钟后留下的表。

## 抽稀反演

先令 $v$ 为 $D$ 上严格正的连续函数，读数取格点限制。对所有路径用同样的 $v$，迭代 (3) 可带上各自端点测试，得
$$
 \begin{aligned}
    &\int F((\mathcal M^o)_v)
          \prod_{j=1}^m f_j(z_{a_j}) h_j(z_{b_j}) e^{-\langle v,L_j\rangle}
                   \,d\Gamma_m\\
    &\hspace{1cm}=
          E F(\mathcal M_v)
          \prod_{j=1}^m\frac{f_j^{\mathsf T} b_v h_j}{n}+o(1).
                                                                    \tag{4}
 \end{aligned}
$$
只用 $v=1$ 及端点一即可得 $\mathcal M^o$ 的紧性。事实上在质量位于任一紧子区间 $[\delta,B]\subset(0,\infty)$ 的圈中，抽稀概率有统一正下界。真空下的保留数紧，于是 (4) 使左边加衰减的保留数紧，按二项尾下界得未抽稀的数紧。因各 $L_j(D)$ 在 $\Gamma_m$ 下紧，由[多路极限](../separated/independent.md#一条新路)可去掉衰减。对可数个质量环带取紧集即得。

抽稀在该拓扑中作用连续。检验非负连续紧支 $\phi$ 的点过程 Laplace 泛函，只须把 $e^{-\phi}$ 换为 $1-q_v+q_v e^{-\phi}$。而抽稀后的有限测度律唯一确定抽稀前的律。确实在任一紧质量环带上 $q_v\ge q_0>0$，可再次独立抽到恒概率 $q_0$。对有限个不交 Borel 块中计数的联合概率母函数，便知道其在 $(1-q_0,1)^k$ 的值。由逐坐标解析唯一性确定原母函数，环带穷竭即可。这里也适用于非归一化的有限测度。

在任一联合聚点上对 (4) 作此反演，端点窗先取非负连续函数。所得是带共同衰减及端点窗的余圈表边缘律等于 $\mathcal M_\infty$ 的律乘以总质量。此步先只得到所有路占据之和与表的独立。为分开每条路，回到 (3)。由归纳假设 $\Gamma_{m-1}$ 的极限已知，取 $A$ 为前面路径的非负有界连续读数，右边极限等于它的 $\nu^{\otimes(m-1)}$ 积分乘以 $E F((\mathcal M_\infty)_v)$ 及最后一路的端点和 Laplace 积分。对左边再作抽稀反演即可，因现在只对最后一路加衰减。变动 $v$ 及最后一对端点窗，由正测度的 Laplace 唯一性得到 (1)。起点 $m=0$ 正是所取真空收敛。

(1) 不要求开迹同层的圈在格点上与开迹避交。也没有把一点根闭迹视为两个独立涂抹的端点。
