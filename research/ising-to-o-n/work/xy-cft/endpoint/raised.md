# 近负腿保留时的任意角边界估计

**条件推导，待复核。** 三维临界自由 XY 取 $\beta_\chi$，假设非零磁场全格距极限 W 和[标准柱曲率上界 H](../crown.md)。记 $x$ 为中心，$\sqrt{g_s},b_s,c_s$ 为轴向一、二、三荷二点的平方根，$\gamma_s=c_s\sqrt{g_s}/b_s^2$。设 $1\le |x-u|=r\le cL$，$c>0$ 小且固定。选同一射线上距 $x$ 分别为 $s,2s$ 的 $p,q$，$s=\lfloor\delta L\rfloor$，$\delta>0$ 是充分小的固定常数，取 $c$ 使 $r\le s/8$。写
$$
      H_s=C(2x-p-q),\qquad
      m_s=\frac{C(3x-u-p-q)}{H_s}.
$$
对给定 $Q_L(x)$ 边界上的任意相位 $\tau$，条件期望满足
$$
 \boxed{\quad
  |E_\tau z_x^2\bar z_u|\lesssim b_r\sqrt{g_L},\qquad
  |E_\tau z_x^3\bar z_u|\lesssim b_L(m_s+b_r\gamma_{s^-}) .
 \quad}                                                            \tag{1}
$$
这里 $s^-=1\vee\lfloor a s\rfloor$，$a>0$ 只依赖模型。选择射线为坐标方向即可。无需 $k_3$ 固定倍可比。

## 边界正场

由[任意相位与全对齐比较](../../ising-ii/annulus/twist.md#任意角度与全对齐比较)，只须对全正边界证明。先在有限图加任意非负纵场 $h$，支于 $Q_L(x)$ 边界，按[实际配对](../crown.md#正场中的实际配对)记正场矩为 $C_h$。下文的无场矩在有限图先同样计算，随后在固定位置送自由穷竭极限。所说正场估计可直接在全格加有限支场后使用，最后在指定边界上送场至无穷大。

对有限表 $D$ 有
$$
             C_h(D)\le C(D)+\sum_{a\in D_-}
                              C_h(a) C_h(D+a)
                    \qquad(\partial D=0).                          \tag{2}
$$
这里 $D_-$ 是负明腿的位置表，$\partial D$ 指有号标签总数。若没有负明腿去到场，所有明腿都在内部配齐，撤去全部场。若某根负腿去到场，先抽它并对余图用单调性。此即所引实际配对。对 $a=x,u,p,q$ 均有 $C_h(a)\lesssim\sqrt{g_L}$，因为给定半径 $L/2$ 的无场内盒以外的全部相位后仍有[全正上界 (1)](../crown.md#三枚负腿以内全正边界由本荷的反射二点控制)。同理取相距 $s$ 的互不交小盒，分别条件化，就有
$$
 \begin{aligned}
 C_h(2x)&\lesssim b_s,\qquad
 C_h(2x-p)\lesssim b_s\sqrt{g_s},\\
 C_h(3x-p-q)&\lesssim c_{s^-}g_s,\qquad
 C_h(x-u)\lesssim g_r .
 \end{aligned}                                                     \tag{3}
$$
最后一项取半径可比于 $r$ 的盒。各界常数在 $0<\delta\le1/16$ 下一致，$s,r$ 有界时可用有限尺度常数。

## 二荷先降一枚

令 $V=C_h(2x-u)$，$V_p=C_h(2x-u-p)$。用 (2)、(3) 和[二荷近腿界](../../embedding/association/residence-power.md#结论)，
$$
            V_p\lesssim b_r g_s+\sqrt{g_L} V .
$$
另一面，在公共点 $*$ 补足场荷，把 $2x-u-*,x-p$ 作[差向交换](../../large-charge/dipole.md#输入和交换)。消去一枚共用 $x$ 后，其余 $x$ 只可去 $*$ 或 $u$，故
$$
    V\, C_h(x-p)
         \le C_h(x)\, V_p + C_h(x-u)\, C_h(2x-p).
$$
分母由无场二点下界至少为 $c_1g_s$。由 $g_r b_s\lesssim b_r g_s$ 可得
$$
                 V\lesssim b_r\sqrt{g_s}+(g_L/g_s)V .
$$
取固定小 $\delta$ 并先取 $L$ 足够大，$g_L/g_s$ 的上极限可任意小。故
$$
                V\lesssim b_r\sqrt{g_s},\qquad V_p\lesssim b_r g_s. \tag{4}
$$
对 $q$ 代替 $p$ 一样成立。这里的隐常数仍可统一于充分小的 $\delta$，在结论 (1) 中才固定 $\delta$。

## 三荷的辅助两腿

置
$$
      U=C_h(3x-u),\quad U_p=C_h(3x-u-p),\quad
      U_{pq}=C_h(3x-u-p-q),\quad H_s^h=C_h(2x-p-q).
$$
由[有限桥下界](../../embedding/association/harmonic-bridge.md#结论)及单调性有 $H_s^h\ge H_s\gtrsim b_s g_s$，$H_s\lesssim b_s g_s$。分别在 $U_p,H_s^h$ 和 $U,H_s^h$ 两表间从剩余的 $x$ 反向，可到负腿 $u$ 或补足用的 $*$。得
$$
 \begin{split}
   U_p H_s^h
       &\le C_h(2x-p) U_{pq} + V_p C_h(3x-p-q),\\
   U H_s^h
       &\le C_h(2x) U_{pq} + 2 V C_h(3x-p-q).
 \end{split}                                                       \tag{5}
$$
由 (2) 还有
$$
    U_{pq}\le m_s H_s+
          C\sqrt{g_L}\big(U_p+U_q+C_h(3x-p-q)\big).
$$
用 (3)–(5)，右边至多
$$
        m_s H_s+C\sqrt{g_L/g_s}\ U_{pq}
                + C\sqrt{g_L}\ b_r c_{s^-}g_s/b_s .
$$
此处 $b_s\lesssim b_r$。进一步减小固定 $\delta$ 可吸收第二项，故
$$
           U_{pq}\lesssim b_s g_s(m_s+b_r\gamma_{s^-}).
$$
再回代 (5) 第二式得 $U\lesssim b_s(m_s+b_r\gamma_{s^-})$，由 $s/L$ 已固定即为 (1)。

## 把近腿系数搬到同一远处

采用[两团同号界 (1)–(2)](far.md)的历史上界、$\Gamma,\lambda$。若 $r\le c L$ 且 $L\le R$，则在对应同一处 $u$ 上有
$$
        |E_\tau z_x^3\bar z_u|
              \lesssim b_L b_r\big(\lambda+\Gamma(R/L)^\nu\big).    \tag{6}
$$
确实相邻的 $s,t\asymp s$ 上[一近两远的交换](../pole/peak.md#一近两远)可在两方向使用，给
$$
                      |m_s-m_t|\lesssim b_r\gamma_{s^-}.
$$
其两项误差各含一枚真三荷对三枚距离为 $s$ 级的普通腿。分母分别用 $H_s,H_t$ 下界，近负腿只出现于一张二荷表中，费用为 $C b_r g_s$。从 $s$ 向 $R$ 作二进求和并令 $t=R$ 为末项即可。

因而对于两中心距 $l\ge C_0 r$，$C_0$ 充分大，两团的任意正反向矩都可按 (6) 在各自的 $l/4$ 盒中相乘。其反号方向尤其得到
$$
 C(3x_1-u_1-3x_2+u_2)
       \lesssim b_l^2 b_r^2
                         \big(\lambda+\Gamma (R/l)^\nu\big)^2.       \tag{7}
$$
式中 $|x_i-u_i|$ 允许在 $[r,2r]$。另有距离两团固定倍 $R$ 的若干普通标签时，若彼此互离，各自也可条件化到 $R$ 级小盒，每枚再付 $C\sqrt{g_R}$。对可碰撞的固定两枚位置，只需取各自盒径为距离的固定小倍，合付该距离的普通二点。
