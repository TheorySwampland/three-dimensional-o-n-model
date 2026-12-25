# 两色振幅输运与中段角响应的能量差

取[固定端标准柱](angle.md)，记两角得分为 $F,G$，固定端实际方向为 $e$，中面为 $J$，曲率 $T>0$。在柱的左半边取一段长度至少 $cR$、距端面至少 $cR$ 的完整柱段 $D$。本页给出一个检验函数，它在角度能量 $O(R^{-2})$ 上与 $F$ 有 $\sqrt T$ 的配对。在[无界纪录](../charge/soft.md)情形，若同一配对只读这段中的振幅，所需能量大一个发散幂。以下是研究推导，待复核。

## 一　振幅输运的二次代价

取两条坐标轴，使固定端方向为 $(\cos\varphi,\sin\varphi)$，$0<\varphi<\pi/2$，横向为 $(-\sin\varphi,\cos\varphi)$。写
$$
         s_i=(a_i\sigma_i,b_i\tau_i),\quad
         a_i=\cos t_i,\quad b_i=\sin t_i,\qquad 0\le t_i\le\pi/2.
$$
给定全部 $t$，$\sigma,\tau$ 是两套独立实场 Ising，单点均值分别为 $M_i,N_i$。记 $h=u+v$，$u,v$ 是固定两端诱导的场，$m_i=\langle s_i\cdot e\rangle$。用[两色标记输运 (3)](../../continuity/scalar-variance/transport.md)，对于只读振幅的光滑 $g$ 有
$$
       \mathbb E[Fg]=\mathbb E\sum_i v_i^u\partial_{t_i}g,\quad
       v_i^u=M_i[u\cos\varphi]\,N_i,\quad
       0\le v_i^u\le M_iN_i,\quad v_i^u+v_i^v=M_iN_i.
$$
在这里可以把该文 (8) 中速度的上界加强到磁化的平方，
$$
 \boxed{\qquad
       \mathbb E[(v_i^u)^2]\le\mathbb E[M_iN_i]
                     \le C \cos\varphi\sin\varphi\,m_i^2 .
       \qquad}                                                       \tag{1}
$$
实际所用场和加权度均有固定上界。振幅律满足 FKG 格条件，$M_i$ 随所有 $t$ 不增，$N_i$ 随所有 $t$ 不减，见[两色正场](../winding/component.md#有限图不等式)。因此 $\mathbb E[M_iN_i]\le\mathbb E M_i\,\mathbb E N_i$。给定 $t_i$ 外的振幅后，$t_i$ 的密度与均匀密度之比有一致上下界，因为给定其余完整角后的单点 Gibbs 核已有此性质。$a_i,M_i$ 在该坐标同向单调，故 $\mathbb E M_i\le C\mathbb E a_iM_i=C\cos\varphi\,m_i$，另一色相同。得 (1)。

对任意只读 $D$ 内振幅的 $g$，置 $\mathcal D(g)=\sum_{i\in D}\mathbb E|\partial_{t_i}g|^2$。由 Cauchy 及 (1)，
$$
     |\mathbb E[Fg]|^2
           \le C\sum_{i\in D}m_i^2\,\mathcal D(g)
           \le C |D| a_R^2 T^{1-\delta}\,\mathcal D(g).            \tag{2}
$$
最后一步才使用三维 $\beta_\chi$ 的非零全格距极限及无界纪录，$a_R,\delta$ 为[一臂增益 (1)](../charge/soft.md)的记号。此处 $D$ 还可为距两端至少 $cR$ 的任何有限点表。特别地，若 $|\mathbb E[Fg]|\ge c'\sqrt T$，则在体积段及单截面上分别需要
$$
        \mathcal D(g)\gtrsim T^\delta/X_R,\qquad
        \mathcal D(g)\gtrsim R T^\delta/X_R .                       \tag{3}
$$
用到 $X_R\asymp R^3 a_R^2$。可在 (2)、(3) 中用振幅光滑函数在相应一阶能量范数下的闭包。

## 二　完整真角的低能见证

取[中面模式](orbit.md)
$$
      H_T=T^{-1/2}\mathbb E[F\mid J] .
$$
其均值为零，二阶矩一，$\mathbb E[FH_T]=\sqrt T$。在 $D$ 中取相邻双层的全部竖边作切口，按[活动切口](diffusion.md#二活动切口的精确能量)使用信号
$$
            \sqrt{\beta\alpha}\,s_i+\sqrt{\beta/\alpha}\,s_j ,
                           \qquad 1\le\alpha\le2.
$$
以 $H_T$ 为要预测的检验，交换左右使检验处于源侧。给出辅助报告 $U$ 后，$F$ 与 $H_T$ 条件独立。故在原格状态上先对辅助噪声积分后，所得预测仍与 $F$ 有精确的 $\sqrt T$ 配对。再对 $\alpha$ 及段中 $m\asymp R$ 对相邻层平均，得到一个预先确定的光滑函数 $g_*$，只读 $D$ 真角，满足
$$
 \boxed{\qquad
      \mathbb E g_*=0,\qquad \mathbb E|g_*|^2\le1,\qquad
      \mathbb E[Fg_*]=\sqrt T,\qquad
      \sum_i\mathbb E|\partial_{\theta_i}g_*|^2\le C/R^2 .
       \qquad}                                                       \tag{4}
$$
这里 $\theta_i$ 是完整的圆周角。能量由各层预测二阶矩差的望远镜给出，和至多 $\mathbb E H_T^2=1$，最后平均时梯度支撑重叠次数至多二。所得函数还有 $\mathbb E|g_*|^4\le 27+9/T$，由[四阶角得分界](orbit.md#二从自相关到面上角密度)及条件 Jensen。用 $H_T$ 的奇截断 $H_T\mathbf1_{\{|H_T|\le M\}}$ 代替，所得函数模至多 $M$，二阶矩和能量界不增加，配对变为 $\sqrt T\,\mathbb E[H_T^2\mathbf1_{\{|H_T|\le M\}}]$。给定 $T\ge1$，可取固定 $M$ 使它至少为 $\sqrt T/2$。

若只要一对相邻格层，在平均前选取能量至多 $C/R$ 的一对即可。每对的配对都相同。将 (3) 与 (4) 比较，振幅和原角的能量门槛比至少为
$$
                          c R^2 T^\delta/X_R\to\infty .
$$
这里 $2\Delta>1$ 已保证正幂差。没有由此断言振幅函数的任意配对都很小。限制在同样的能量尺度是必要的。

## 三　条件符号必须承担的响应

令 $g$ 为任意固定光滑真角函数，以 $\mathbb E_t$ 记给定全部振幅后的条件符号期望。记 $R_i$ 为条件符号密度的 $t_i$ 对数导数。这是一条有限表上的中心化得分，具体为
$$
  R_i = \mathcal H_i-\mathbb E_t\mathcal H_i,\qquad
  \mathcal H_i=-b_i\sigma_i\Big(h_i\cos\varphi+
                            \sum_j J_{ij}a_j\sigma_j\Big)
              +a_i\tau_i\Big(h_i\sin\varphi+
                            \sum_j J_{ij}b_j\tau_j\Big).
$$
对 $\mathbb E_t g$ 应用输运恒等式。其导数等于 $\mathbb E_t\partial_{t_i}g+\operatorname{Cov}_t(g,R_i)$，其中对 $g$ 求导保持两个符号不动。于是
$$
  \mathbb E[Fg]=
      \mathbb E\sum_i v_i^u \partial_{t_i}g
       +\mathbb E\operatorname{Cov}_t
             \Big(g,F+\sum_i v_i^u R_i\Big).                         \tag{5}
$$
在 $D$ 内 $\partial_{t_i}g$ 是真正的角导数乘 $\pm1$。因此第一项在 (4) 的能量下至多
$C\sqrt T\,\sqrt{X_R/(R^2T^\delta)}=o(\sqrt T)$。结论是
$$
 \boxed{\qquad
     \mathbb E\operatorname{Cov}_t
             \Big(g_*,F+\sum_i v_i^u R_i\Big)
                  =\sqrt T+o(\sqrt T) .
       \qquad}                                                       \tag{6}
$$
一致于两色轴方向。这里 $R_i$ 的和在全柱上求，不能限制到 $g_*$ 的机械支撑。给定振幅后，括号内的协方差只涉及两套铁磁 Ising 的线性场及边能量响应，它们分别乘上原振幅的函数。若能对 (4) 中的检验把这个余项估到固定小于一的比例，就排除无界曲率纪录。若只对截断检验估计，可先把 $M$ 取得充分大。尚未证明该余项上界。
