# 四分量振幅标记按相邻边的正分部

**研究推导，待复核。** 接[两份振幅的和](../frame/coefficient.md)与[固定合并图](../../../../phase-diagram/work/doubling/merged.md)。下文在同势两块各取两轴。分部对任意非负测试成立，且两种标记共用同一份无色合并图边缘。

## 两种标记和两类边

有限零场铁磁图，单位四分量球面，无自环。以 $\tau=+,-$ 表两块 $X=(x_1,x_2),Y=(y_1,y_2)$，令 $a_i=|X_i|^2,D_i=2a_i-1$。取两份独立全图，第二份加撇，$\Delta A=A-A'$，$U=D+D'$。标号 $\sigma=+$ 时 $P_\sigma$ 为第一块同一坐标乘 $\sqrt2$ 的偶数枚外腿的乘积，$\sigma=-$ 时换第二块。允许固定重合位置及非负窗。写
$$
     \mu_\sigma[F]=\langle P_\sigma F\rangle,\qquad
     \nu_i^\sigma(\phi)=\sigma\mu_\sigma[\Delta D_i\,\phi(U)] .
$$
这正是所引页的两份标记，因为可交换两份图。

各份图按两块展开每条边指数，$n_{e\tau}$ 为副本数。外腿都在第一份。记 $l_{i\tau}$ 为该点该块外腿数，置
$$
     k_{i\tau}=\tfrac12(l_{i\tau}+\sum_{e\ni i}n_{e\tau}),\qquad
     d_i=k_{i+}+k_{i-},\qquad M_i=d_i+d_i'.
$$
第二份的 $l'$ 均为零。积分角后仅需整数 $k,k'$，权重非负。以下也用 $\mu_\sigma$ 表这一展开。允许读出外腿位置和各块各边的合并重数 $n_{e\tau}+n'_{e\tau}$，特别是 $M_i$。定义
$$
 \begin{aligned}
     \lambda^\sigma_{e\tau}(F)&=\sigma\tau\,
                       \mu_\sigma[\Delta n_{e\tau}\, F],\\
     \lambda^\sigma_{i\tau}(F)&=\sigma\tau\,
                       \mu_\sigma[\Delta k_{i\tau}\, F],\qquad
     \lambda^\sigma_i=\lambda^\sigma_{i+}+\lambda^\sigma_{i-}.
 \end{aligned}
$$
$\lambda_i^\sigma$ 是相邻边各出一半，加该点外腿各出一半的 $\mu_\sigma$。上述 $\lambda$ 在**全部合并重数及逐点振幅无序对** $\{a_j,a'_j\}$ 上都是正测度。下面给出它们的具体抽样，再证对任意有界 Borel 测试
$$
 \boxed{\quad
   \nu_i^\sigma(\phi)=
        \sum_{\tau=\pm}\lambda^\sigma_{i\tau}
        \left[(2-\tau U_i)\int_0^1
              r^{M_i+3}\phi(U_{\ne i},r^2 U_i)\,dr\right].
        \quad}                                                       \tag{1}
$$
测试内可另读合并重数、外腿位置及其余点的无序对。特别 $\phi$ 不读 $i$ 处振幅时，直接在被积项外乘 $(2-\tau U_i)/(M_i+4)$ 即可。固定合并重数，若 $\phi\ge0$ 且不读 $i$，则有绝对常数 $c>0$ 使
$$
    \frac c{(M_i+4)^2}\lambda_i^\sigma(\phi)
          \le \nu_i^\sigma(\phi)
          \le \frac4{M_i+4}\lambda_i^\sigma(\phi).                    \tag{2}
$$

## 半边选择与逐点独立积分

逐点只给出两份振幅的无序对，以公平号 $\epsilon$ 排序，使活动块在第一份的半径为 $c+\epsilon s$，第二份为 $c-\epsilon s$，其中 $c,s$ 为较大和较小半径的半和、半差。另一块先交换两份的编号，亦得同一 $\epsilon$ 的这种表示，$c,s$ 换为该块的半和、半差。故 $\sigma\tau\Delta n_{e\tau}$ 正是该块新编号下的重数差。

每块两角写成 $\alpha-\gamma,\alpha+\gamma$，按独立均匀 $\alpha,\gamma$ 积分。给真键 $e=ij$ 的每个合并副本的两根半边各选 $\eta=0,1$，分别给顶点因子 $c,\epsilon s$。去掉公因子二，若两端选择相同，取
$\cos(\alpha_i-\alpha_j)\cos(\gamma_i-\gamma_j)$，不同则取
$\sin(\alpha_i-\alpha_j)\sin(\gamma_i-\gamma_j)$。把这个副本改成两份之差，只需互换该规则中的正弦和余弦。对一条边上的全部选择差副本的位置求和就插入了重数差。活动块外腿也各在 $c,\epsilon s$ 中选择，另在 $\cos\alpha\cos\gamma,\sin\alpha\sin\gamma$ 中选择。

角积分是实数的平方。平均 $\epsilon$ 要求各点被选到的 $s$ 的总数为偶数。于是在给定全部离散选择后，每点剩下相互独立的无序对，先验是两份独立均匀 $[0,1]$ 的无序对，另乘
$$
                 c_+^{p_+}s_+^{q_+}c_-^{p_-}s_-^{q_-} ,
          \qquad \sum_\tau(p_\tau+q_\tau)=2M_i.                       \tag{3}
$$
这给 $\lambda$ 所需正性，也给出比只保留 $U$ 更细的一份抽样。边的阶乘权及外腿常数都跟随原展开，角变量有界，涉及一枚重数的求和仍绝对收敛。

## 在标记点积分

固定两份分别的重数后，给定其余数据，$a_i$ 是参数 $(k_{i+}+1,k_{i-}+1)$ 的 Beta 变量，第二份独立同式。对光滑 $\phi$，一维分部给
$$
    \mathbb E[(d_i+2)D_i\phi(U)]
      =(k_{i+}-k_{i-})\mathbb E[\phi(U)]
               +\mathbb E[(1-D_i^2)\partial_i\phi(U)].
$$
将两份相减。用 $\Delta(D_i^2)=U_i\Delta D_i$ 及
$2\Delta((d_i+2)D_i)=(M_i+4)\Delta D_i+U_i\Delta d_i$，得到
$$
     \nu_i^\sigma\big((M_i+4)\phi+2U_i\partial_i\phi\big)
       =\sum_\tau\lambda^\sigma_{i\tau}((2-\tau U_i)\phi).
$$
在每张合并表上代入 (1) 内的积分作测试，左边算子与积分互逆，对 $r$ 作一次微分即可。再由有限测度的唯一性得到 (1)。

为证 (2) 的下界，只须在 (3) 的每种非零权上证
$\mathbb E(2-|U_i|)\gtrsim 1/(M_i+1)$。将较大、较小的 $a$ 写成 $\cos^2(t-u),\cos^2(t+u)$，其中 $0<u<\min(t,\pi/2-t)$。则
$$
  c_+=\cos t\cos u,\ s_+=\sin t\sin u,\qquad
  c_-=\sin t\cos u,\ s_-=\cos t\sin u,\qquad
  U_i=2\cos(2t)\cos(2u).
$$
Jacobian 为 $2(\sin^2(2t)-\sin^2(2u))$。取 $h=1/(10\sqrt{M_i+1})$。将 $t<h$ 平移至 $t+h$，保持 $u$ 不动。Jacobian 与正弦因子均不减，余弦因子合计至多损失固定倍数，因为 $\cos(2h)^{2M_i}\gtrsim1$。靠近 $\pi/2$ 的一端同理向内平移。故 $h\le t\le\pi/2-h$ 承载固定比例，在其上 $2-|U_i|\gtrsim h^2$。上界直接由 (1)。

## 忘掉分面后的共同边缘

只保留外腿位置、逐边总重数，合称 $\Gamma$。第一份图按[球面指定配对](../reconnect/edgecount.md#结论)展开，全部端腿配对求和，第二份取独立真空。用 $\Pi$ 表这份带接合的无色测度，质量为 $\langle P_\sigma\rangle$。令 $L_e$ 为第一份所有外腿间链的过边次数，$L_i$ 为它们在 $i$ 处的总接合数，$T_i$ 为[实际时间](../traceaxis/active.md#普通链的绝对时间)。对任意 $\Gamma$ 上的 $F$，
$$
 \boxed{\begin{aligned}
    \sum_\tau\lambda^\sigma_{e\tau}(F)&=\int L_e F\,d\Pi,\qquad
            \lambda_i^\sigma(F)=\int L_i F\,d\Pi,\\
            \nu_i^\sigma(F)&=\int T_i F\,d\Pi
                            =\int\frac{L_i}{d_i+2}F\,d\Pi .
 \end{aligned}}                                                      \tag{4}
$$
首行因每条闭圈等概取两块之一，外腿间链全在活动块。次行可在 $i$ 先插入两枚带块符号的腿，它们互接及落在闭圈都相消。亦可直接对上述 Beta 均值用逐圈染色，第二份无贡献。时间均值是每枚接合 $1/(d_i+2)$。该式说明两种标记可以先共用 $\Gamma$，且 $\lambda_i^\sigma$ 与 $\nu_i^\sigma$ 在 $\Gamma$ 上的换权只需一个局部次数。

若度数、边强及外腿总数一致有界，记 $h_i=\nu_i^\sigma(1)$。对任意固定 $b>0$，
$$
                \lambda_i^\sigma(e^{bM_i})\le C_b h_i .              \tag{5}
$$
确实在 (4) 最后一份 $T_i$ 权下切开一枚实际接合，得到多两枚固定于 $i$ 的外腿的指定配对，保留原真边表。新图第一份的半度恰多一。对两份图分别用[有限颗星的重数界](../reconnect/edgecount.md#结论)，再以 $d_i+2\le M_i+2$ 换回 $L_i$ 权即得。
