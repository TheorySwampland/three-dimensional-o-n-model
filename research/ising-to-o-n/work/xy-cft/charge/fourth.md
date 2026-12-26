# 真空外壳与自由盒预测的四臂误差

**格点推导，待复核。** 三维最近邻零场自由 XY 在 $\beta_\chi$，假设[标准柱曲率](../../os/vector/twist.md)一致有界。以下给[从真空回到自由盒](../stress/common.md#从真空到自由盒)的有限尺度版本，不另设两端共同事件的检验。取 $1/2<\sigma<3/4$ 如[小接线](../smoothing/pin.md)。记 $p$ 为全格自由律，
$$
   P_s=E_p[Z\mid\partial Q_s],\qquad
   a_s(Z)=E_p|P_s|,\qquad
   m_s(Z)=E^{\rm free}_{Q_{4s}}|P_s|.
$$
令 $1\le t$，$s=64t$，$L\ge64s$。任意 $Z$ 支于 $Q_t$，实或复均可。则
$$
   \boxed{\qquad
       m_L(Z)\le C a_s(Z)+ C(s/L)^{4\sigma}m_t(Z).
   \qquad}                                                          \tag{1}
$$
此处 $4\sigma>2$。只须普通原格预测，允许 $Z$ 的上确界随格距改变。$s/t$ 稍作固定比例改变也可用同一证明。

## 一次内外两切

设 $S=\partial Q_s$，$I=Q_{16t}$。记 $q$ 为从 $p$ 切断 $I$ 的穿界键后的自由律，$\pi$ 为 $Q_{4L}$ 自由律，$Q$ 为从 $\pi$ 再切断 $I$ 的穿界键后的自由律。只读 $S$ 时，令 $\alpha=dp_S/dq_S$。由[双切口配分比](../smoothing/collar.md#两次拆边的同点相乘)有
$$
                  d\pi_S=\chi\alpha\,dQ_S,\qquad 1\le\chi\le C.
$$
在 $p$ 中先把 $Z$ 换成 $P_t$，再在半径 $4t,16t$ 同时切两次。对 $\partial Q_t,S$ 的联合记录用[固定比例删边支配](../../ising-ii/annulus/twist.md#任意记录与删边集合)，删后记录相互独立，前者所在图正为自由 $Q_{4t}$，后者边缘正为 $q_S$。因此对任意非负 $f(S)$ 有
$$
          E_p[f\,|P_s|]\le E_p[f\,|P_t|]
                              \le C m_t(Z)E_q f.
$$
即 $0\le\alpha|P_s|\le C m_t(Z)$，不须单独估计 $1/\alpha$。

现在在**已切 $I$** 的共同图上用[完整真角表的四臂比较 (2)](../risk/affinity.md#自由外图对整张真角表的平方-hellinger-损失)。改动只在 $Q_{4L}$ 外沿，所读点在 $Q_s$ 内，故对每个有界非负 $F(S)$，
$$
             E_Q F\le C E_q F+C(s/L)^{4\sigma}\|F\|_\infty .
$$
取 $F=\alpha|P_s|$，右端第一项恰为 $C a_s(Z)$。由近邻分隔，$P_s$ 也给 $\pi$ 下对 $S$ 的预测。于是 $m_L(Z)\le E_\pi |P_s|=\chi E_Q F$，得 (1)。

## 一个幂次阈值

若 $Z_n$ 支于 $Q_{o(n)}$，对所有固定充分小的 $\lambda>0$ 都有
$$
     a_{\lfloor\lambda n\rfloor}(Z_n)\longrightarrow0,\qquad
     \limsup_n m_{\lfloor\lambda n\rfloor}(Z_n)
                                  \le C_0\lambda^{-p_0},\qquad
                              p_0<4\sigma ,
$$
则 $m_n(Z_n)\to0$。取 $t=\lfloor\lambda n\rfloor$，用 $a_{64t}\le a_t$，先送 $n$ 再送 $\lambda\downarrow0$ 即可。若不要求收敛为零，任取 $u<4\sigma$，把 (1) 先固定 $L/t$ 足够大再迭代，也给出
$$
      m_L(Z)\le C_u\left[(r/L)^u m_r(Z)+
               \max_{r\le s\le L}(s/L)^u a_s(Z)\right]               \tag{2}
$$
对 $Z$ 支于 $Q_r$、$L\ge r$ 成立。具体地，选足够大的固定整数 $b$，每步令 $t=\lfloor L/b\rfloor$，$L\ge br$ 时误差系数不超过 $(2b)^{-u}/2$（可先取 $u>0$）。每步乘 $(L/r)^u$，后一项收缩至多一半。在 $r\le L<br$ 用 $m_L\le C m_r$，这可在 $Q_{4L}$ 切出 $Q_{4r}$ 并先换成 $P_r$。$u\le0$ 的版本由同一单步有界比较得到。

由[整板夹心](../stress/sandwich.md)，(1) 和 (2) 也上盖两端相隔固定倍 $L$ 的整板算子范数。尤其在[真空外壳消失](../stress/vacuum.md)的磁不可见情形，次数至多二的插入已全部消失，无须先给内洞反向一致绝对连续。
