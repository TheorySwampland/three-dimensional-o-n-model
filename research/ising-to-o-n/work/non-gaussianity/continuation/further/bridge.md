# 普通桥预测的有限尺度代价

**研究推导，待复核。** 用[互信息](message.md)和[纵横差](curvature.md)估计大盒中整行二点、单点预测及普通桥的预测。用物理精度 $T/R^2$ 可以显式追踪 $T$ 增长时的代价。以磁精度 $U/(R^3 g_R)$ 计则有 $R g_R$ 的损失。[跨距比较](../alternative.md#结论)给 $R g_R\to0$，所以不能用假定 $R g_R$ 有正下界的固定剂量极限解决问题。用公共随机时钟消掉损失的证明在[另一页](clock.md)。

## 给横向轴增加一份独立报告

取[本批约定](README.md)的 $X,Y,Z$ 三根带 $\sqrt2$ 的轴。在直径至多 $C R$ 的格盒 $E$ 里读 $D\subset E$ 上的 $Y$，报告 $O_s=sY_D+W_s$，原单位精度 $0\le s\le t=T/R^2$。全篇 $R\ge1,\ T\ge1$。令
$$
   K_{ij}=\widehat{X_iX_j},\quad m_i=\widehat Y_i,\quad
   D_i=K_{ii}-\widehat{\operatorname{Var}}Y_i,\quad
   J_i=R^{-1}\sum_{j\in E} K_{ij}^2 .
$$
取 $f$ 支在 $E$，$\|f\|_2\le C/R$，$r_i=K_{if}$。对 $1<p<4$，原报告律有
$$
 \boxed{\begin{aligned}
 \left\|\sup_{s\le t}\sqrt R(|m_i(s)|+|r_i(s)|)\right\|_p&\le C_p T^{1/4},\\
 \left\|\sup_{s\le t}\sqrt{J_i(s)}\right\|_p&\le C_p T^{1/2},\\
 \left\|\sup_{s\le t}\sqrt{R D_i(s)}\right\|_p&\le C_p T .
 \end{aligned}}                                                      \tag{1}
$$
一致于根 $i\in E$。常数也依赖盒和窗的上界及 $N$。首行不要求窗非负，后两行没有用到窗。$t>1$ 时可直接用有界性及 $|E|\le C R^3$。下证 $t\le1$。

$m_i$ 直接用[单点预测 (1)](message.md#结论)。加读 $V=X_f+\xi$，噪声标准正态且独立，用末时报告得
$$
 r_i=\mathbb E\left[V\mathbb E[X_i\mid O_t,V]\mid O_t\right].
$$
$V$ 由[红外支配](../../../continuity/ergodic.md#一任何平移不变态的高斯支配)有各固定阶的一致矩，因为盒内格林核算子范数为 $O(R^2)$。额外精度 $ff^\top\preceq C^2t I$，用同一单点估计，取略高于 $p$ 且小于四的矩，Hölder 即得首行末时结论。对两列鞅用 Doob 即可。

现在另加读整盒 $V'=\sqrt t X_E+\xi'$，置 $M_i=\mathbb E[X_i\mid O_t,V']$。给定 $O_t$，对任意可依赖 $O_t$ 的单位向量 $v$，
$$
     t |(K v)_i|^2
      =|\mathbb E[(v^\top V')M_i\mid O_t]|^2
      \le(1+t\|K\|_{\rm op})\,\mathbb E[M_i^2\mid O_t].
                                                                    \tag{2}
$$
这里 $K$ 限于盒 $E$。下节证明任意 $a<\infty,\ a\ge1$ 有
$$
                 \big\|1+t\|K\|_{\rm op}\big\|_a\le C_a T^{3/2}.   \tag{3}
$$
用 $v$ 沿第 $i$ 行，$M_i$ 仍有所有 $p'<4$ 的 $C_{p'}t^{1/4}$ 界。所以 $2\le p<p'<4$ 时
$$
        \|\sqrt{J_i}\|_p
           \le C_{p,p'}(Rt)^{-1/2}T^{3/4} t^{1/4}
           = C_{p,p'} T^{1/2}.
$$
行向量为鞅，再用 Doob。最后[纵横差 (3)、(4)](curvature.md#变差与最大矩)中的 $R A_i(t)$ 至多为 $T\sup J_i$，故得第三行。小于二的矩由二阶矩给出。

## 增长精度下的算子范数

把 $E$ 增大为边长 $\asymp R$ 的整分块盒，在原报告下考察增大后的 $K$。分块边长 $l\asymp t^{-1/2}$，令 $P$ 是块平均，$Q=1-P$。取 $l=\max(1,\lfloor c t^{-1/2}\rfloor)$，$c$ 足够小。块数 $O(T^{3/2})$。低频用
$$
   t\|P K P\|_{\rm op}\le t\operatorname{tr}(P K P)
            =\mathbb E[t\|P X\|^2\mid O_t],
$$
每块右端的贡献在每个固定矩上一致有界，由红外支配即可。下文只考虑 $l>1$。

用整盒的两份标准化报告 $U=\sqrt t Y+\zeta$、$V'=\sqrt t X+\xi'$，$O_t=\sqrt t\,U_D$。令 $L$ 为联合律相对独立标准噪声的密度，$L_H$ 为两份高频部分的相应密度。由[高通报告 (3)](../../replica/high.md#删去块均值的报告)，
$$
    \log\mathbb E_\gamma L_H^2\le C R^3 t^2 l\le C T^{3/2}.
$$
给定高频，低频报告仍为混合高斯平移，密度比至多为观测到的低频向量模平方之半的指数。所以
$$
 (\log L)_+\le(\log L_H)_++(\|PU\|^2+\|PV'\|^2)/2 .
$$
首项在真实律下超过 $C T^{3/2}+x$ 的概率至多 $e^{-x}$，其余两项由低频真信号和噪声之和逐块估计。故 $\|(\log L)_+\|_a\le C_a T^{3/2}$。

取给定 $O_t$ 后的 $QKQ$ 最大单位特征向量 $v$，可限在 $Q$ 上。令 $F=(v^\top Q V')^2/4$，纯噪声下 $\mathbb E_\gamma e^F=\sqrt2$。真实律下有 $\mathbb E e^{F-\log L}=\sqrt2$，于是 $\|F\|_a\le C_a T^{3/2}$。但 $4\mathbb E[F\mid O_t]=1+t\|QKQ\|_{\rm op}$。加低频估计并用 $K\succeq0$ 得 (3)。

## 带正底的窗和普通桥

回到 $n=R^3,\ g=g_R,\ b=b_R,\ q=b/g$。置 $H_R=1+1/(Rg)$。本节用 $1<\kappa<3/2$ 的可积二荷纪录。取分离磁窗或[有正底的光滑大窗](../../elliptic/forecast/start.md#允许磁窗在盒内有正的底)，即原格点上 $f_j=f_{\rm mac}(j/R)/(n\sqrt g)$，$f_{\rm mac}\ge0$，并假定 $r_i^0=\mathbb E X_iX_f\asymp\sqrt g$ 于读数盒 $D$ 上。置
$$
     a_i=\widehat{X_i X_f Y_i},\quad y_i=a_i/r_i,\qquad
     I_i=\widehat{X_i X_f Z_i Z_f},\quad I_i^0=\mathbb E I_i .
$$
令 $\pi_i$ 为报告按 $r_i/r_i^0$ 偏置的律，$y_i$ 是该律下对真实 $Y_i$ 的预测。[同点比较 (4)](../../replica/tilt.md#一根标记腿下的同点预测)给 $|y_i|\le |m_i|+\sqrt{D_i}$。由 (1) 的证明及 Hölder，任意 $1\le p<3,\ U\ge1$，
$$
     \boxed{\displaystyle
       \left\|\sup_{s\le U/(ng)}
                \frac{|y_i(s)|}{\sqrt g}\right\|_{L^p(\pi_i)}
                   \le C_p H_R^{3/2+3/(4p)} U^{1+1/(4p)} .}                         \tag{4}
$$
确实 $T=\max(1,U/(Rg))\le H_R U$，由 (1) 的首项 $m_i$ 和末项，$\sup |y_i|/\sqrt g$ 在原律小于四的各阶矩范数至多 $C_p H_R^{3/2} U$。对窗的额外报告 $V=X_f+\xi$，有 $ff^\top\preceq C/(ng) I$，且 $X_f$ 有各阶一致矩，由[磁窗配对](../../discovery/charge.md#带重数的两端)及 $\mathbb E X_f^2=O(1)$。按 (1) 首项的证明得 $r_i/r_i^0$ 的小于四的各阶矩范数至多 $C_p H_R^{3/4} U^{1/4}$。当精度超过一时仍可用有界性。用末时的 $r_i/r_i^0$ 换律即得 (4)。

加上[固定阶校准](../../saturation/newton/match.md#固定阶系数的二阶收敛)的 W、磁链子列假设，$U$ 固定。令 $\alpha$ 为该列的磁链系数，$m_i^{\rm lin}$ 为按真实原律的最优线性预测，$C$ 为 $Y_D$ 的格点协方差。则
$$
 \boxed{\displaystyle
    \sup_{i\in D}
       \left\|\sup_{s\le U/(ng)}
            \frac{|y_i(s)-\alpha q m_i^{\rm lin}(s)|}{\sqrt g}
       \right\|_{L^2(\pi_i)}=o(H_R^{9/8}).}                          \tag{5}
$$
此式记录确定精度下的损失。若目标为 $\sqrt g$ 或更小的 $b/\sqrt g$ 单位，不能从 (5) 推出均方误差趋零。

### 证明带正底时的收敛

先证明末时 $s_*=U/(ng)$ 在原律下有
$$
   \left\|(r_i-r_i^0)/\sqrt g\right\|_2+
   \left\|(m_i-m_i^{\rm lin})/\sqrt g\right\|_2+
   \mathbb E\left|a_i-\alpha q r_i^0 m_i^{\rm lin}\right|/g=o(1).
                                                                  \tag{6}
$$
分离窗正是[逐根结论 (1)](../../replica/root.md#结论)。下面指出证明中遇到接触的各处。首两项只需大盒中横向二点的 Hilbert–Schmidt 收敛、真实预测与线性预测的整盒误差、$f$ 的二范数及平移，按[平移回一枚给定的根](../../replica/root.md#平移回一枚给定的根)，不用分离。

第三项的[降精度证明](../../replica/root.md#降到所需的固定剂量)中，唯一可能依赖空带的输入是对每个固定次数 $k$，给定根时下列系数在计数二范数下的逼近，
$$
    \|\mathbb E[X_iY_i X_f Y_D^{\otimes k}]
                -\alpha q r_i^0\mathbb E[Z'_i(Z')^{\otimes k}]\|_2
                              =o(b(ng)^{k/2}),\qquad Z'\sim N(0,C).
$$
按[去对角证明](../../saturation/newton/match.md#固定阶系数的二阶收敛)，先将 $X_f$ 腿看成自由位置。出现的唯一带根二荷矩阵为 $\mathbb E[X_iY_i X_jY_l]$。在 $j,l$ 同时近根的子矩阵估计中，正方向另取分离壳窗，不用最终的 $f$，见[大窗的子矩阵界](../../elliptic/forecast/start.md#允许磁窗在盒内有正的底)。该子矩阵除以 $bng$ 后，半径 $\epsilon R$ 的 Hilbert–Schmidt 范数为 $O(\epsilon^{3-2\kappa})$。单腿近根的平方可积性由 $2\kappa<3$。故收缩到有正底的 $f$ 仍成立。相同理由给 $I_i^0/(r_i^0)^2=\alpha q+o(q)$。

为明确截断次序，取任意更大固定倍率 $U'$。对 $s_*$ 的有界测试先降精度表示为 $U'$ 的测试，再对匹配高斯作 Hermite 截断。固定次数的比较用上述系数。对截断差 $F$，有
$$
        \mathbb E[|a_i F|]/g
               \le C\left(\mathbb E[(r_i^2/g)|F|^2]\right)^{1/2}
$$
由同点比较和[行高矩 (5)](curvature.md#三维整盒行平方和的高于一次的幂)。固定截断后，由该式中 $r_i/\sqrt g$ 的高于二的矩，以及[固定倍率密度的正矩](../next/seams.md#临界格点的结论)和高斯多项式的固定阶矩，乘积一致可积。故先令 $R$ 趋无穷，由首项收敛和[报告总变差](../../replica/noise.md#从定阶张量到总变差)，右侧只剩常数乘匹配高斯的二阶尾范数。此尾随截断次数几何下降，因降精度在白化坐标的相关系数一致小于一。高斯线性项按条件期望降精度，最后由同一总变差和一致矩换回真实报告律。得 (6)。

现在取鞅 $a_i-\alpha q r_i^0 m_i$。由 (6) 其末时一阶矩为 $o(g)$，整程上确界除以 $g$ 依概率趋零。$r_i/r_i^0$ 同理整程趋一。且
$\sup|m_i-m_i^{\rm lin}|/\sqrt g\to0$
依概率成立。确实在时参 $v=sng$ 下，令 $B=C/(ng)$，$O(v)$ 为 $Y_D/\sqrt{ng}$ 的单位速率报告，$\bar m,m^{\rm G}$ 为该单位的真实预测及线性预测。$m_i^{\rm lin}/\sqrt g=\sqrt n[B(I+vB)^{-1}O(v)]_i$。其创新系数范数至多 $\sqrt n\|B_{i,\cdot}\|_2=O(1)$，漂移绝对值至多 $C\|\bar m-m^{\rm G}\|_2$。由[后验张量](../../replica/noise.md#结论)，后者在整个有界时段一致有 $o(1)$ 的任意固定阶矩。用 (6) 的末时估计减去漂移再用 Doob 即可，同时得到线性预测上确界的所有固定矩。

因此 (5) 中的上确界在原律下依概率趋零。以 $F$ 表示该上确界，由[行高矩 (5)](curvature.md#三维整盒行平方和的高于一次的幂)及同点比较，在原律下有 $\|F\|_{2+\epsilon}=o(1)$，可取充分小的 $\epsilon>0$。另一方面 $\|F\|_{4-\eta}\le C_{\eta,U} H_R^{3/2}$。取 $a=4-\eta$，用 Hölder，
$$
      \|F\|_{L^2(\pi_i)}
          \le \|r_i/r_i^0\|_{a}^{1/2}\|F\|_{2a/(a-1)} .
$$
令 $\eta>0$ 充分小，则 $1/(2a/(a-1))$ 严格大于 $1/(2(2+\epsilon))+1/(2(4-\eta))$。故最后一个范数至多为上述两范数几何平均，得 $o(H_R^{3/4})$。乘首因子即得 (5)。
