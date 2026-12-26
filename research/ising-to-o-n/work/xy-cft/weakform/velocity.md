# 任意严格正的反向曲率给半径的精确渐近速度

**条件定理，研究推导待复核。** 取[单侧半群](semigroup.md)的三维自由 XY、$\beta_\chi$、W 及常数 $0<h\le1$。等价地，在[物理测试](shape.md)上设
$$
            P_{y^2}[P_u\xi]-\Re\langle P_u^2\xi,P_{y^2}\xi\rangle
                                            \ge h P_u[\xi] .
$$
记 $H=\mathsf M^2/4,\ Q=R^2,\ R=\widehat R$，$V=\operatorname{Dom}\sqrt H\cap\operatorname{Dom}R$。$L=i[Q,H]$ 总按[一次项形式](../copy/harmonic.md#半径截断的基本式)解释。这里仅需要曲率的一侧有界。

## 结论

若 $v,Hv\in V$，有增强的下界
$$
 \boxed{\qquad
  \mathcal R(v):=\Im L(Hv,v)
              \ \ge\ h H[v]+(1-h)\frac{L[v]^2}{4Q[v]} .
       \qquad}                                                       \tag{1}
$$
分母为零时相应商读作零。对任意 $v\in V$ 置
$$
          q(t)=Q[e^{itH}v],\qquad
          E=H[v],\qquad B(t)=q(t)-t q'(t)+t^2 E .
$$
$q$ 连续可微，$B\ge0$，并且
$$
     t^{2h-2} B(t)\quad\text{及}\quad t^{2h-2}B(-t)
                   \quad\text{在 }t>0\text{ 上递减}.                  \tag{2}
$$
故对 $|t|\ge2$，
$$
 \boxed{\quad
      \left|t^{-2} q(t)-E\right|\le C_h(E+q(0))
       \begin{cases}
             |t|^{-2h}&0<h<1/2,\\
             |t|^{-1}\log|t|&h=1/2,\\
             |t|^{-1}&h>1/2 .
       \end{cases}
        \quad}                                                      \tag{3}
$$
特别，任何正下界都强迫平均半径平方的主项精确等于动能。不用把原阈值升到一。当 $E>0$ 时，$r(t)=\sqrt{q(t)/E}$ 为正凸函数，且有 $rr''\ge h(1-r'^2)$ 的分布不等式。这里只说向量上二次矩的速度，未要求每条光面能量轨迹都满足同一动力学。

## 先用等距性再对能量取一侧导数

对[等距半群](semigroup.md#结论) $U_t$，$t\ge0$，有
$$
    \frac d{dt}\langle w,U_t v\rangle=i L(w,U_t v),\qquad
                  L[U_t v]=L[v]\qquad(v,w\in V).                   \tag{4}
$$
第一式按[径向一次项的弱导数](../copy/drift.md#径向一次项)证明。为核对只用正时间，先由 $H[U_t v]\le e^{-2ht}H[v]$ 和 $R U_t=e^t U_t R$ 得 $U_t$ 在 $V$ 强连续。在零处是图弱连续及范数上极限，随后用半群律和有界性。对正紧半径内的光滑紧支张量 $w$ 乘 $b$ 的核心向量，第一槽的弱导数只用 $w$ 属于生成元伴随的域。因生成元在核心上反对称，该导数与原先相同。以积分式按 $V$ 图范数逼近正紧段上的一般测试，再用该文的零端截止 (5) 及 $U_t$ 固定零端得到所有有界半径测试。最后按 $V$ 连续性和稠密性放开半径。第二式取 $\langle U_t v,U_{t+s}v\rangle=\langle v,U_s v\rangle$ 在 $s=0$ 的右导数。

对实数 $a$，由径向相位和半径伸缩有
$$
 \begin{aligned}
    H[e^{-iaQ}v]&=H[v]+a L[v]+a^2 Q[v],\\
    H[U_t e^{-iaQ}v]
       &=H[U_t v]+e^{-2t}\big(a L[v]+a^2 Q[v]\big).
 \end{aligned}
$$
第一式在有界半径直接按相位展开，再由图逼近及 $|L[v]|\le2\sqrt{Q[v]H[v]}$ 延至 $V$。第二式用 $U_t e^{-iaQ}=e^{-ia e^{-2t}Q}U_t$ 及 (4)。由 (2) 所用的[单侧收缩](semigroup.md#结论)，得
$$
    H[U_t v]-H[v]\le(e^{-2ht}-1)H[v]
                    +(e^{-2ht}-e^{-2t})(aL[v]+a^2 Q[v]).
$$
若另有 $Hv\in V$，左端至少为 $2\Re\langle Hv,(U_t-1)v\rangle$。除以 $t$ 令 $t\downarrow0$，按 (4) 得
$$
             \mathcal R(v)\ge h H[v]-(1-h)(aL[v]+a^2 Q[v]).
                                                                    \tag{5}
$$
在 $a$ 中优化给 (1)。没有对 $U_t v$ 在 $H$ 图范数强求导。

## 平移后的相位

先以半径有界的 $\zeta$ 作 $v=g(\epsilon\sqrt H)\zeta$，其中 $g$ 为偶 Schwartz 函数，Fourier 变换光滑紧支，$g(0)=1$。按[余弦传播的图逼近](curvature.md#把下界用在整条平移轨道上)，$v_t=e^{itH}v$ 在 $V$ 中光滑，且
$$
          q'=L[v_t],\qquad q''=2\mathcal R(v_t),\qquad
                   |q'|\le2\sqrt{qE}.
$$
这里只须用 $\cos(t\sqrt H)$ 在 $R$ 上传播速度至多 $1/2$，两次微分按 $V$ 中的 $v_t,Hv_t,H^2v_t$ 取即可。因此 $\sqrt q$ 的 Lipschitz 常数至多 $\sqrt E$，且
$$
       B(t)=t^2 H[e^{iQ/t}v_t]\ge0\qquad(t\ne0).
$$
在 (5) 取 $a=-1/t$，当 $t>0$ 时
$$
              B'(t)=2t(E-\mathcal R(v_t))
                                   \le 2(1-h)B(t)/t .
$$
以 $-t$ 替代路径参数也成立，得 (2)。再用
$$
         \frac d{dt}\left(\frac{q(t)-t^2 E}{t}\right)
                            =-\frac{B(t)}{t^2}
$$
和 $B(\pm1)\le C(q(0)+E)$，从一积分并对负半轴同样计算，得到 (3)。

上述向量在 $V$ 中稠密。确实先用光滑有界半径截断，再作余弦平滑，见[半径截断的基本式](../copy/harmonic.md#半径截断的基本式)。利用 $\sqrt q$ 的 Lipschitz 界于差向量，得时间轨道在 $V$ 中局部一致收敛，$q,q'=L[v_t]$ 也局部一致收敛。于是 (2)–(3) 在 $V$ 中成立。若 $E>0$，由[零半径仅有零质量](semigroup.md#传到零半径)知 $q(t)>0$。在平滑测试上由 (1) 对 $\sqrt{q/E}$ 求二阶导数给出 $rr''\ge h(1-r'^2)\ge0$，在每个紧时间段上由 $C^1$ 收敛即得一般情形的分布不等式。
