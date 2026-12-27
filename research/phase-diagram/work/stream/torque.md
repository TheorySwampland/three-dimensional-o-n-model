# 只假设各向同性零磁化时可用一个比键差低阶的被动场

研究推导，待复核。三维三、四分量最近邻。活动平面 $P=(X,Y)$，被动块 $Q=Z$ 或 $(Z,W)$，在真实模型取
$$
     \gamma=\kappa+q,\quad q\ge0,\qquad
                      t\sum_i X_i+h\sum_i Z_i,\quad h\ge0 .
$$
用 $t$ 作活动场，$h$ 作被动场。键强在固定正紧段。先取偶周期，令
$$
 m_L(h)=E_{\kappa,\kappa;0,h} Z_0,\qquad
 S_L(h)=m_L(h)/h,\qquad
 \chi_L(q,h)=\sum_x E_{\gamma,\kappa;0,h}X_0X_x,\qquad
 m_L(q,h)=E_{\gamma,\kappa;0,h} Z_0 .
$$
$S_L(0)$ 取连续值。$S_L(h)=\chi_L(0,h)$。这里 $S_L$ 是单个横坐标的量。用 $m(h),S(h)$ 表各向同性图上的体极限，正场时存在。以 $M_P(q,h)$ 表真实压强在 $t=0$ 的右导数。

## 实际参数带

若 $h>0$ 且 $6q S(h)<1$，则
$$
 \boxed{\begin{aligned}
  S(h)&\le\liminf_L\chi_L(q,h)\le\limsup_L\chi_L(q,h)
                                  \le\frac{S(h)}{1-6q S(h)},\\
  \frac{m(h)}{1+6q S(h)}
       &\le\liminf_L m_L(q,h)\le\limsup_L m_L(q,h)\le m(h),\\
        M_P(q,h)&=0,\qquad
        M_P(q,0)\le \frac{\sqrt2\,m(h)}{\sqrt{1-6qS(h)}} .
 \end{aligned}}                                                     \tag{1}
$$
只有第一行的上界及末行需要 $6q S(h)<1$。若 $m_*(\kappa)=0$，取任意 $d>135/7$，在 $0<q\ll1$ 上特别有
$$
        h\ge C_d q^{d/(d-1)}
                   \quad\Longrightarrow\quad M_P(q,h)=0,\qquad
                  M_P(q,0)\le C_d q^{1/(d-1)} .                     \tag{2}
$$
由[两种记录 (2)](../anisotropy/combine.md#终点横向磁化率与两种稀疏记录)代入可得。幂 $d/(d-1)>1$，所需场为 $o(q)$。假若只知各向同性无序开区间，将 $\gamma$ 取在其内任一紧段，$\kappa=\gamma-q$ 即可，常数一致。这个结论仍保留一个实际的弱轴场，不是[固定温差定理](transfer.md)所用的零场假设。

## 带有方向的 Ward 式

在 $t=0$ 取共同转动 $DX=Z,\ DZ=-X$，对 $X_0$ 分部积分，
$$
 h\chi_L(q,h)=m_L(q,h)+q
         \sum_{ij\text{ 有向邻边}} E(X_0 X_i Z_j).                 \tag{3}
$$
有向邻边两个方向各记一次。给定活动半径表，两个块条件独立。零场活动二点递增，被动 $Z_j$ 的条件均值非负且递减，两者的单调性分别用圆周 Ginibre 及有非负场的符号或圆周比较。两块配分给出的表律满足 FKG 格条件。因此
$$
        0\le E(X_0 X_i Z_j)\le E(X_0 X_i)m_L(q,h) .
$$
同一格条件给 $\chi_L(q,h)$ 随 $q$ 不减，$m_L(q,h)$ 随 $q$ 不增，因只增加活动键。代入 (3) 即得
$$
       h\chi_L\le m_L(q,h)(1+6q\chi_L)\le m_L(h)(1+6q\chi_L)
$$
及 (1) 的前两行。$h=0$ 时对固定有限周期先取极限，同样的第一行上界在 $6qS_L(0)<1$ 时成立。

## 保留被动场和撤去被动场

在 $h$ 固定时，实际活动场 $t$ 的 Lee–Yang 性由[球面锥管](../../../ising-to-o-n/work/continuity/cone-source.md#实铁磁图)给出，因 $\gamma\ge\kappa$ 且被动场为实数。$X$ 反号对称，故对每点压强 $p_L$ 有
$$
       0\le p_L(t,h)-p_L(0,h)\le t^2\chi_L(q,h)/2 .
$$
可在沿实方向的稳定多项式逼近上配对纯虚根，再取极限，或用配分的一阶整函数乘积。因此只要 $\limsup_L\chi_L(q,h)<\infty$ 就有 $M_P(q,h)=0$。又对 $t\ge0$ 有 $p_L(t,0)\le p_L(t,h)$，对被动 $Z$ 反号及 Jensen 即得，而 $p_L(0,h)-p_L(0,0)\le h m_L(h)$。取极限并用割线，
$$
                t M_P(q,0)\le h m(h)
                              +t^2\limsup_L\chi_L(q,h)/2 .
$$
优化 $t$ 即证末行。若已有统一的各向同性周期磁化率上界 $S_L(0)\le S_0$，也可直接用 $h=0$ 及 $6q S_0<1$，此时得到无被动场的活动较强无序邻域。
