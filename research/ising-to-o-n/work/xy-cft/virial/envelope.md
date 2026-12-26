# 两侧同号裂腿的历史比及稀疏偶极

**研究推导，待复核。** 取三维最近邻零场 XY 在 $\beta_\chi$ 的全格自由态。点名作一枚正荷，$C(P)$ 为整数荷矩，$G_{xy}=C(x-y)$，$K(x)=C(2x-2\cdot0)$。置
$$
      X_l=\sum_{Q_l} G_{0x},\qquad a_l=X_l/l^3,\qquad
      Y_l=\sum_{Q_l}K(x),\qquad
      L_l=\max_{2^j\le l,\ j\ge0}(2^j)^{3/2} a_{2^j}.
$$
以下假设 $Y_l=l^{o(1)}$。距离取 $r(x,y)=1+|x-y|_\infty$，所有点位都在某个固定次幂 $R^A$ 以内，$A$ 任取固定数。以 $\preceq$ 表示允许一致的 $R^{o(1)}$ 因子。记
$$
 \begin{gathered}
      \phi(r,t)=\min(1,L_r/L_t),\qquad
      t(p,q;a,b)=\min_{i=p,q,\ j=a,b} r(i,j),\\
      \Psi(p,q;a,b)=\phi(r(p,q),t)\phi(r(a,b),t),\qquad
      M(p,q;a,b)=G_{pa}G_{qb}+G_{pb}G_{qa}.
 \end{gathered}
$$
由[滑动红外](../../infrared/scale.md)及[严格下界](../axis/strict.md)，有某个 $\delta>0$ 使
$$
 \begin{gathered}
     l^\delta\lesssim L_l,\qquad 1\le L_l/L_s\lesssim (l/s)^{1/2}\quad(l\ge s),\\
     r^{-3/2+\delta}\lesssim G_{xy}\lesssim r^{-3/2}L_r
                                    \qquad(r=r(x,y)).
 \end{gathered}                                                    \tag{1}
$$
这些界也说明在固定倍率内改半径只影响 $L$ 的常数。

## 真空下的两侧增益

有
$$
             C(p+q-a-b)\preceq \Psi(p,q;a,b) M(p,q;a,b).            \tag{2}
$$
可有重合。先取普通单端无限臂的一访 $P(x)$。对 $r=r(x,0)$，
$$
       P(x)+\sqrt{K(x)}\preceq G_{0x}/L_r.                          \tag{3}
$$
确实在[任意方向的荷比 (1)](../../large-charge/directionalratio.md)用达到 $L_r$ 的过往二进指标。该文的平滑分母至少为 $L_r$，分子至多 $O(\sqrt{Y_{2r}})$，对数损失由 (1) 吸收。距离取整可将 $r$ 减半再取最大点。有界距离直接用正性。故由[无穷远三角 (2)](../drift/cone.md#小锥和两端)，
$$
                 C(2p-a-b)\preceq G_{pa}G_{pb}/L_{t(p,p;a,b)}.
                                                                    \tag{4}
$$

下面说明当 $L_t/L_{r(p,q)}$ 超过某个 $R^{o(1)}$ 阈值时，
$$
        C(p+q-a-b)\preceq L_{r(p,q)}
                      \big[C(2p-a-b)+C(2q-a-b)\big].                \tag{5}
$$
写 $r=r(p,q)$。此时可要求 $r\le t/\log^5 R$。从 $r$ 起，取首个刷新 $L$ 的二进半径 $k\le t/\log^4 R$。若没有这一点，则 $L_t/L_r\lesssim\log^2 R$，可归入阈值内。故
$$
       L_r\le L_k\lesssim L_r,\qquad X_s/X_k\lesssim(s/k)^{3/2}
                   \quad(1\le s\le k).
$$
由[两向纪录 (1)、(5)](../winding/record.md)，$b_k=\sqrt{K(ke_1)}$ 满足[裂腿单段 (4)](../pole/split.md#二荷纪录处的一段)所需的二荷纪录条件，且 $a_k/b_k\preceq L_k$。后式一致于 $k\le R^A$，有界 $k$ 由正性支付。取该文的锚点为 $a$，辅助端为 $b$。在两近点周围 $8k$ 范围内，距每一远端的二点均与原值可比，见[相对梯度 (3)](../../large-charge/directionalratio.md#结论)及 (1)。由 (3) 对 $u=p,q$ 有 $P(a-u)/G_{au}\preceq 1/L_t$，故只要阈值压过所用的固定个数次幂损失，就满足该文的上限假设。得到 (5)。

若两侧均在阈值内，(2) 由复 Wick 得到。若仅正侧超过阈值，用 (5)、(4) 及二点可比，负侧同理。若两侧均超过阈值，先用 (5)，再对各项的另一侧用 (5)，最后用 (3) 控制 $K$。这证明 (2)。

## 允许的共同背景

固定有限个中心 $u_i$，各给半径 $d_i$，$\min_i d_i\to\infty$，$d_i\le R^A$，相距至少 $c\max(d_i,d_j)$。这里 $c>0$ 为任意固定数。以下外点均须距 $u_i$ 至少 $c d_i$，允许改变固定的 $c$。令 $s_i$ 为在 $d_i/L_{d_i}$ 之前达到 $L_{d_i/L_{d_i}}$ 的二进半径，置
$$
    v_i=u_i+s_i e_1,\quad W_i=G_{u_i v_i},\qquad
    D_I=\sum_{i\in I}(v_i-u_i),\qquad
    C_I(P)=C(D_I+P)/C(D_I).
$$
任一子集 $I$ 只要求相对于所用的中心满足外点条件。由 (1) 及[普通纪录上的轴值比较](../winding/record.md#两方向的纪录传递)，
$$
    L_{s_i}\gtrsim \sqrt{L_{d_i}},\qquad
    W_i\asymp s_i^{-3/2}L_{s_i}\gtrsim d_i^{-3/2} L_{d_i}^2.          \tag{6}
$$
这里取较短的偶极，目的是对任何方向的实际二点值都能保留下界。

事实上对任意外点 $a,p$，对 $x,y\in\{u_i,v_i\}$，
$$
       G_{px}\asymp G_{pu_i},\qquad
       G_{px}G_{ya}=o(1) W_i G_{pa}.                                \tag{7}
$$
第一式由 $s_i\le d_i/L_{d_i}$ 和相对梯度。设 $T$ 为 $p,a$ 到 $u_i$ 的距离的大者，$l$ 为小者。若 $l\le T/\log^4 T$，则较长一腿与 $G_{pa}$ 可比。另一腿至多 $C d_i^{-3/2}L_{d_i}=o(W_i)$。其余情况由 (1)
$$
   \frac{G_{px}G_{ya}}{G_{pa}}
        \lesssim (\log T)^{12} T^{-3/2-\delta}L_T^2
        \lesssim (\log T)^{12} T^{-\delta}d_i^{-3/2}L_{d_i}^2,
$$
得 (7)。若只需涉及其中一个中心的 (7)，外点与其他中心的距离不限。

由此任意子集 $I$、外点 $p,a$ 有
$$
  C(D_I)=(1+o(1))\prod_{i\in I}W_i,\qquad
  C_I(p-a)=(1+o(1))G_{pa}.                                         \tag{8}
$$
即使任意反转各偶极方向也成立。确实分别用复 Wick，除把每枚偶极内部配对的主项外，每一配法中存在两腿从同一偶极跨到外部。按 (7) 收缩这两腿，反复做完，任一非主项为小量。Ginibre 对这些偶极余弦及可选的 $\cos(\theta_p-\theta_a)$ 给出全体定向的平均至少是主项。项数固定即得 (8)。

## 保留两侧增益

任意四个外点有
$$
       \boxed{\quad C_I(p+q-a-b)\preceq \Psi(p,q;a,b)M(p,q;a,b).\quad}
                                                                    \tag{9}
$$
对 $|I|$ 归纳，空集是 (2)。记 $i\in I$，$J=I\setminus\{i\}$，$v=v_i,\ u=u_i,\ W=W_i$，$F_J(p,q;a,b)=C_J(p+q-a-b)$。以 $D_J+p-a$ 作第二荷表，按[差方向交换 (3)](../../large-charge/dipole.md#输入和交换)，从 $v$ 出发，终点只能为 $u,b$。用 (8)，
$$
 \begin{aligned}
   W G_{pa} F_I(p,q;a,b)\lesssim {}
     & F_J(p,q;a,b) F_J(p,v;a,u)\\
     &+F_J(p,q;a,u) F_J(p,v;a,b).
 \end{aligned}                                                      \tag{10}
$$
首行 $M(p,v;a,u)\lesssim G_{pa} W$ 由 (7)。第二行展开四项也有
$$
        M(p,q;a,u)M(p,v;a,b)\lesssim W G_{pa} M(p,q;a,b).
$$
事实上四项分别用 (7) 收缩 $G_{qu}G_{vb}$、$G_{qu}G_{va}$、$G_{pu}G_{vb}$ 或 $G_{pu}G_{va}$。

剩余的关键是
$$
         \Psi(p,q;a,u)\Psi(p,v;a,b)\lesssim \Psi(p,q;a,b).           \tag{11}
$$
若 $u$ 与四点的距离都至少为 $t/10$，分别在两项保留正侧和负侧的原增益即可。若 $u$ 离正侧距离 $h<t/10$，则离负侧至少 $t/2$，$v$ 亦同，因为 $s_i=o(h)$。第二因子保留负侧增益，两个正侧增益的乘积至多为
$$
       C\phi(r,h)\phi(r+h,t)\lesssim\phi(r,t),\qquad r=r(p,q),
$$
由 $r(p,v)\lesssim r+h$ 及 $L_{r+h}\lesssim\max(L_r,L_h)$。靠近负侧时交换两侧，第一因子保留正侧增益。故 (11) 成立，代回 (10) 即证 (9)。

这个交换保留了同号腿靠近时的两次尺度比。若只把短偶极向真空逐一拆开，首个靠近正侧的偶极可能截短一根远腿，此时只能看到上式的第一段。
