# 四次分部积分保住另一端的实际磁响应

**研究推导，待复核。** [第三窗的双端费用](../fock/reserve.md)在三、四分量用未归一的两端响应之积，代价中有一次总变差。本页改用四次矩，适用于所有固定有限 $N\ge3$，总变差取二次，保留第二端实际响应的三分之一次幂。

## 结论

任意有限零场铁磁球面图，整数 $N\ge3$，允许不等的初始平方半径。以 $V$ 表按 $\sqrt2s^1$ 及实际半径的初图二点。沿普通桥，$V_t$ 表当前图二点，$V_*$ 表末图二点，$\zeta$ 表寿命。取任意非负窗 $w,u,f$，记
$$
 \begin{gathered}
      h=V(w,f),\qquad b=V(u,f),\qquad d^2=V(u,u),\\
      P_t=V_t(f,f),\qquad
                  B_t=\operatorname{Var}_{[0,t]}P .
 \end{gathered}
$$
设 $P_0\le K$，$K\ge1$。给定 $0<\eta\le1$、$L\ge0$，在未归一 $w\to u$ 桥上有
$$
 \boxed{\quad
   \mu_{wu}\{\exists t\le\zeta:\ |P_t-P_0|\ge\eta,\ B_t\le L\}
       \le C K^{4/3}\frac{(\eta+L)^2}{\eta^4}
                                   h\,b^{1/3}d^{2/3}.
        \quad}                                                       \tag{1}
$$
反读全桥时可把 $w,u$ 对换，变化及变差也从反端重新起算。若没有总变差的截断，仍有[只付一端实际响应](change.md#结论)的结果。除 (1) 以外，以下证明对任意将 $|P_t-P_0|,B_t$ 分别限制在 $\eta,L$ 以内的停时给出相同右端乘 $\eta^4$ 的四阶矩界。

## 以真实终窗起算另一端的响应

先取 $w\to f$ 归一桥，$h>0$，往下所有期望都写出两枚真端。在任一停时 $t$，
$$
               \mathbb E_{wf} V_t(u,f)
                            \lesssim K^{1/3} b^{1/3}d^{2/3}.
                                                                    \tag{2}
$$
事实上由[两端一般窗的高荷下界 (1)](kernel.md#两端都取一般窗)及[弱端删一根 (2)](kernel.md#一根弱端以后的下界)，在当时图上有
$$
       V_t(u,f)^3\lesssim V_t(f,f)V_t(u,u)
                       \mathbb E_{wf}[V_*(u,f)\mid\mathcal H_t].
$$
$\mathcal H_t$ 是此前的真桥资料。已终止时也由 Cauchy 成立。对三项用 Hölder，前两项各按[任意两弱端的全程上界 (2)](balance.md#结论)平均。末项用[同号两臂比较](../spur/barrier.md#有限图的不等式)，
$$
              h\,\mathbb E_{wf} V_*(u,f)=R(w,f;u,f)\le h b ,
$$
其中 $R$ 为两条指定桥的共表质量。这给 (2)，无须在停时截断任何一项。

## 任意停时的平方差

回到 $\mu_{wu}$，$M_t=\mathbb E_{wu}[P_*\mid\mathcal H_t]$，
$D_t=P_t-M_t$。在未终止时用 $i$ 表活动点。按[空轴二次型](revisit.md#在闭迹上停下)，
$$
    |D_t|\le A_t+2\sqrt{P_t A_t},\qquad
            A_t=\frac{V_t(i,f)V_t(u,f)}{V_t(i,u)} .
$$
同时由[两弱端的一次矩上界 (1)](orbit.md#有横向平面的有限图)在当前图重启，$|D_t|\lesssim P_t$。所以 $D_t^2\lesssim P_t A_t$，已终止时两者置零。给定任一停止规则，只在 $P_t\le K+1$ 时保留结果，消去 $A_t$ 的分母并在相同前缀上改用 $f$ 末端，得到
$$
     \int\mathbf1_{\{P_t\le K+1\}}D_t^2\,d\mu_{wu}
          \lesssim K h\,\mathbb E_{wf} V_t(u,f)
          \lesssim K^{4/3}h\, b^{1/3}d^{2/3}=:H .                  \tag{3}
$$
可将绝对常数计入 $H$。换端后如未成功，取终止时刻作上界。初始响应为零时，桥没有相应质量或变化恒零。若图不连通，先按起端所在的连通分量处理。另一分量的 $P$ 加性常数在 $D$ 中消去，各项再以非负性放大。

## 对路径有限变差项作四次分部积分

令 $X_t=P_t-P_0$。在 $|X_t|$ 首次达到 $\eta$、总变差 $B_t$ 首次要超过 $L$ 或终止中取最早者 $\sigma$。总变差用严格越限时刻的下确界，以保留在 $B=L$ 的区间。若此时已到达 $|X|=\eta$ 也计成功。取
$$
                      m=\sup_{\tau\le\sigma}\int X_\tau^4\,d\mu_{wu},
$$
上确界遍历真停时。在 $[0,\tau]$ 上 $X$ 是连续有限变差过程，$M$ 为鞅，$X_0=0$，故
$$
 \begin{aligned}
    \tfrac14\mathbb E_{wu}X_\tau^4
       &=\mathbb E_{wu}\int_0^\tau X_t^2 D_t\,dX_t
             +\tfrac13\mathbb E_{wu}[(M_\tau-P_0)X_\tau^3],\\
    \tfrac1{12}\mathbb E_{wu}X_\tau^4
       &=\tfrac13\mathbb E_{wu}[D_\tau X_\tau^3]
                         -\mathbb E_{wu}\int_0^\tau X_t^2 D_t\,dX_t.
 \end{aligned}
$$
可对有界鞅用通常分部积分，有限图上方差和寿命均有确定上界。首项乘回桥质量后，由 (3) 及 $|X_\tau|\le\eta$ 至多为 $C\eta\sqrt{H m}$。第二项先把 $dX_t$ 放成 $dB_t$，再以 $B$ 的反函数积分到 $L$，每个高度都是停时。具体可用 $\inf\{t:B_t\ge l\}\wedge \tau$，$0<l<L$，只在 $l\le B_\tau$ 时计入。平坦段对 $dB$ 没有贡献。每个高度的 $X_t^2|D_t|$ 未归一积分都至多为 $C\sqrt{Hm}$。于是
$$
                   m\lesssim(\eta+L)\sqrt{H m}.
$$
在 $\tau=\sigma$ 使用即可。这里在变差积分中的误差只须支付平方，避免直接比较高分量的两枚键能。

## 旧点的返回试验

在任一真实 $w\to f$ 桥停时用当前图重启，取 $u$ 为预先选定的非负窗。若此前已满足 (1) 左侧的变化与变差条件，往后任意真停时 $s$ 都有
$$
 \mathbb E_{wf}
       \left[\mathbf1_{\{\text{达标},\,s<\zeta\}}
                     \frac{V_s(I_s,u)}{V_s(I_s,f)}\right]
            \lesssim K^{4/3}\frac{(\eta+L)^2}{\eta^4} b^{1/3}d^{2/3}.
$$
直接按达标前缀换终点。特别 $u=\delta_y$，$q_y\le1$ 时，若达标以后还要在 $c_s=V_s(I_s,f)/q_s(I_s)\le r$ 的时候回到 $y$，取首次检查成功，概率至多为右边乘 $(N/2)r$。当 $y$ 是启动时的活动点，$b$ 也可用当时的 $c$ 上控。故在[临界宽纪录](duration.md#结论)的情形，固定 $\eta,L$，用 $\sup c=O_{\Pr}(R^{-5/198})$ 以后，两端的真实响应一起贡献 $R^{-10/297}$。精确地，在启动时 $P\le K,c\le C_0 R^{-5/198}$，达标后要求回访时 $c_s\le C_0 R^{-5/198}$，条件概率至多 $C_{N,K,\eta,L,C_0} R^{-10/297}$。此处还没有去除 $L$ 的代价。
