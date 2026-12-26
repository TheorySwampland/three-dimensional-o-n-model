# 全质量压强唯一性与大盒的开边界积分

**研究推导，待复核。** 取[小场事件](guard.md)的固定处方、参数及充分小的电荷。每个 $N$ 在边长 $5^N M$ 的容许环面上用原有限体积配平，裸作用增加 $\frac12 t\epsilon^2\sum_x\rho_x^2$。记 $V=(dM)^3$，$p_{N,M}(t)=V^{-1}\log Z(t)$。每层取热力学极限时得到[冻结中心的压强](../gauge/thermal.md#从压强到全部紧支窗) $p_N$，记
$$
       P_N(t)=p_N(t)-p_N(0)-tp_N'(0).
$$

## 结论

存在唯一凸函数 $P$ 使
$$
        \boxed{\qquad P_N(t)\longrightarrow P(t)
                \quad\text{在整个实轴局部一致。}\qquad}              \tag{1}
$$
特别在 $P$ 的每个可微点，任意连续聚点的热场均值密度均为 $-2eP'(t)$。左右斜率不相等的点、它们的跳幅与单侧斜率也与子列无关。以上仍使用选定的规则化和配平处方。单靠 (1) 没有得到一般质量处联合律或谱隙的唯一性。

另有[开边界盒的双向压强界](#开边界盒)，把同一结果表示成可以和局部质量形变拼接的正积分。

## 只在细层改参数

以下先固定 $T\ge1$，$|t|\le T$。取 $H$ 充分大，$N>H$，$a_j=d5^{-j},\ g_j=e\sqrt{a_j},\ \ell_j=-\log g_j$。记
$$
         \mu_t=\mu_*+\frac{t\epsilon}{2e^2},\qquad
         5^{N-H}|\mu_t-\mu_*|\le \frac{T a_H}{2e^2}.
$$
用[高层重编号](../gauge/pressure.md#选一个共同的停止高度)，在高度 $H$ 以上两份轨道都满足共同的无移除局部上界及逐层定理。只需令 $H$ 增大使右端足够小。记 $r_H=r_{H+1}$ 为停止高度使用的半径，余下各级用原标准半径。$\mathrm{winL}$ 在 $H$ 及更高处只用 $r_{H+1}$ 起的半径，$\mathrm{omW}$ 在 $H$ 不用半径，故[高处成功事件](guard.md#结论)保持不变。

在同一个 $H$ 格上令
$$
 \begin{aligned}
       V_H^t(q,Y)&=\mathrm{eLh}(H,Y,q)
                           +\mathrm{wLh}_{\mu_t}(H,Y,q),\\
       I_H(t)&=\int_{\mathcal W_H}
                 e^{-\sum_q V_H^t(q,Y)}\,d\mathrm{vol}(Y),\\
       D_H(t)&=-\mu_t\epsilon^2 (5^NM)^3
           +\sum_{h=H}^{N-1}\frac{V}{a_h^3}
            \left[248\log\frac{g_{h+1}}{2\pi}
                     -\log\pi+249\log(2\pi)\right]
             -\sum_{h=H}^{N-1}\sum_q \mathrm{vS}_{\mu_t}(h,q).
 \end{aligned}                                                       \tag{2}
$$
这里省略 $N,M$ 的依赖，$\mathcal W_H$ 和折叠半径 $\lfloor r_H/4\rfloor$ 如[高层截断](cut.md)。配分取归一角、复标量 Lebesgue 的口径。若原配分用其它固定体积常数，在 $D_H$ 上加同一个不随 $t$ 变化的数。

在真实配分中乘 $\mathbf1_{E_H}$。该乘积只留空结构的高层窗口、主值整数和 $\mathcal W_H$。因此直接使用[高层换元](cut.md#截断)与[窗内逐站比较](cut.md#有效密度)，无须在原最粗高度用 $\mu_t$ 建气体。$\mu_t$ 的变化对真实高斯核、换元及所有窗口无影响。步雅可比和活动积分常数分别见[每步变量](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperOnen.lean#L37-L49)和[空族恒等式](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAdmF.lean#L205-L213)。由[全部成功的下界 (1)](guard.md#结论)，
$$
 \boxed{\quad
  \left|p_{N,M}(t)-\frac{D_H(t)+\log I_H(t)}{V}\right|
      \le C_T\big(e^{-c\ell_H^4}
                     +a_H^{-3} e^{-\gamma K\ell_H/200}\big).
 \quad}                                                             \tag{3}
$$
注意第一个指数控制从真实配分删去事件补集的每体积对数损失。无需把整个大环面上的实际成功概率估到接近一。

## 真空项与稳定轨道

对 $|t|\le T$，
$$
       V^{-1}|D_H(t)-D_H(0)-tD_H'(0)|
                                \le C_T\,a_H^{1/2}\ell_H^{24}.       \tag{4}
$$
只有 $\mathrm{vS}$ 的和有非线性。由[实带窗真空积分](pressure.md#分解配分)的表达式以及[仅在内部步上的二阶估计](../gauge/pressure.md#去掉共同的线性项)，按原 $t$ 求二阶导数，每步每物理体积至多
$$
         C_e\,a_j^{-1}
              \big(g_j^3\ell_j^{24}+g_j^4+a_j^2g_j^2\big),
                          \qquad j=H+1,\ldots,N.
$$
其中内部步的软钉下界是固定的。尺度换算为每步站数 $V/a_j^3$，质量变化对相应轨道的因子 $a_j/(2e^2)$，平方后得到上述系数。几何求和即给 (4)，没有将固定末层压强的有界余项拿来作无穷小差分。

对于固定的充分大 $H$，在任意两个 $N_j,N'_j\to\infty$ 与最终整除每个固定整数的共同最粗边长 $M_j$ 上，
$$
      \sup_{q,Y\in\mathcal W_H}
          |V_H^t(q,Y;N_j,M_j)-V_H^t(q,Y;N'_j,M_j)|
                                           \longrightarrow0.        \tag{5}
$$
在 $t=0$ 已有[逐站比较 (4)](cut.md#有效密度)。在当前 $t$，把停止高度 $H$ 当新零层，增加的输入为 $s5^{-(N-H)}$，$s=ta_H/(2e^2)$。两份原始轨道在每个固定高度的提取系数已一致。新轨道的细端差仍匹配，因为[稳定方向公式](contraction.md#为何细端必须相配)使两边在新高度 $k$ 发生的变化都是 $5^{-k}s+o(5^{-k})$。用[匹配后的收缩](contraction.md#匹配细端后无剩余差)与[逐站恢复](site.md)，即得 (5)。这里两边始终保留原配平 $\mu_*$，并不在新零层重新配平。

## 压强比较

固定 $0<\tau<1$，取到 $[-\tau,0]$ 包含于[有隙唯一性区间](reconstruct.md#结论)。在该区间 $P_N(-\tau)$ 已有唯一极限。确实每点 $P_N'$ 是以零为中心的热场均值密度乘 $-1/(2e)$，由联合律唯一性及局部指数矩收敛，由[压强的统一局部界](../gauge/thermal.md#从压强到全部紧支窗)可积分。

对 $p$ 记
$$
          \mathcal B_t p=p(t)-p(0)
                             +(t/\tau)(p(-\tau)-p(0)).
$$
它消去一切仿射函数。取任意两列层号，并如 (5) 取共同 $M_j$，可使三个质量点的热力学误差皆不超过 $1/j$。由 (5) 的逐点指数差及正实积分，在固定 $H$ 上两端的 $V^{-1}\log I_H$ 在三个点分别相差 $o_j(1)$。因此由 (3)–(4)，
$$
 \limsup_j|\mathcal B_t p_{N_j}-\mathcal B_t p_{N'_j}|
 \le C_{T,\tau}\big(e^{-c\ell_H^4}
              +a_H^{-3}e^{-\gamma K\ell_H/200}
                            +a_H^{1/2}\ell_H^{24}\big).
$$
先送 $H\to\infty$，再用 $\mathcal B_t p_N=P_N(t)+(t/\tau)P_N(-\tau)$ 得逐点唯一。凸函数在紧集上的一致 Lipschitz 界给 (1)。均值由[单侧导数夹逼](../gauge/thermal.md#导数作为正测度)确定。

## 开边界盒

取 $L=d5^{A H}$，$A\ge21$ 为任意固定整数。最粗边长 $M$ 取 $2L/d$ 的充分大倍数。$B$ 是高度 $H$ 的半开立方，含 $(L/a_H)^3$ 个站，保留全部内部键。取 $\mathcal U_B$ 为下列约束。

* 每个实际标量模长 $|z_H|\le C_0\ell_H^2$，$C_0$ 如[单盒成功事件](guard.md#闭盒中的读数)。
* 存在该盒上的站相位，将每个内部键的主角降至不超过 $C_1 g_H\ell_H^2$ 的绝对值，$C_1\ge1$ 固定。

用原角 Haar 及复标量 Lebesgue 测度，定义
$$
      I_{H,B}(t)=\int_{\mathcal U_B}
                    \exp\left(-\sum_{q\in B^-}V_H^t(q,Y)\right)
                                          d\mathrm{vol}_B(Y),
      \qquad B^-=\{q\in B\colon d_T(q,B^c)>r_H\}.
$$
内点所读的折叠背景在原大环面上计算，但只用相应球内的变量。则
$$
 \boxed{\quad
 \left| p_{N,M}(t)-\frac{D_H(t)}{V}
                       -\frac{\log I_{H,B}(t)}{L^3}\right|
 \le C_{T,A}\left(e^{-c\ell_H^4}
       +a_H^{-3} e^{-\gamma K\ell_H/200}
                          +\frac{r_H}{L a_H^3}\right).
 \quad}                                                             \tag{6}
$$
固定的变化如向内再舍去 $C r_H$ 格步、给两个阈值乘固定大于一的常数都允许。也可取与 $5^{A H}$ 可比的整数为 $L/d$。

**由齐次压强给开盒下界。** 在物理边长 $L$ 的每个闭盒规定[全部小盒成功](guard.md)和上述第二个条件，后者也取三轴反射的全部八种网格。只读大盒内部键，每个所需的粗键都由相邻两块内的原数据求得。单盒失败率至多
$$
 C(L/d)^3 e^{-c\ell_H^4}+C(L/a_H)^3 e^{-c'\ell_H^4}
                                            \le C_A e^{-c''\ell_H^4}.
$$
第二项由[盒内实小规范](reconstruct.md#局部小规范)的证明，将实势阈值取 $C_1\ell_H^2$。在长度 $L$ 的盒内，线性常模势的方差至多 $C (L/a_H)^2/(M5^H)^3$，仍有一致界。逐层真粗面满足小角条件的失败率为 $C(L/a_H)^3 e^{-c/g_H^2}$。此处构造势可以使用盒外数据，所估计的存在事件本身只读盒内键。用[棋盘式 (5)](guard.md#反射复制)，全体大盒同时成功的每物理体积对数损失至多 $C_A e^{-c''\ell_H^4}$。

在配分中保留该事件后，所有正向高处窗口均成立。舍去除 $E_H$ 和各正向盒 $\mathcal U_B$ 外的要求，所得上界可按 (3) 的高层换元计算。在 $\mathcal W_H$ 上各站 $|V_H^t|\le C g_H^{-2}$，由[折叠数据的小场界](cut.md#有效密度)。删去 $B^-$ 外的站项，每物理体积只付
$C g_H^{-2} r_H/(L a_H^2)$。最后删掉 $\mathcal W_H$，跨盒键自由积分为一，其余正好分解成开盒积分的乘积。各盒用相同的逐站平移协变函数，故得 (6) 所需下界。

**由开盒拼接回环面。** 对每盒在满足约束的配置上选择一份规范，允许角上界增为两倍。可逐序取满足放大条件的第一组有理相位，故选择可测。每条跨盒键在这组规范下限制主角于 $[-g_H,g_H]$。每条付 $O(\ell_H)$ 的对数体积。如此所得全表必在 $\mathcal W_H$。逐面主角至多 $8C_1g_H\ell_H^2$，标量及协变差分别由 $C_0\ell_H^2,2C_0\ell_H^2$ 控制，均满足 $2K\ell_{H+1}^8$ 的相应条件。用同样的舍边成本给 $I_H(t)$ 下界。跨键代价每体积 $C\ell_H/(L a_H^2)$ 可吸收，结合 (3) 得另一方向。这里从未要求把开盒内的相位变换用于改变积分变量，仅用它指定跨键允许的弧。
