# 径向任意阶荷表的统一常数

**研究推导，待复核。** 三维临界自由 XY。取[径向四腿](span.md)的合格半径、$\Lambda,\Theta,G,A$，置 $V_s=\Lambda_s^{1/2}$。偶极层的分隔取 $M_*$ 足够大，使 $\eta=\log_{M_*}2<1/4$。[传递因子](factor.md)、[重合端比较](active.md)均用此分隔。以下结论的常数与插入数、所用半径及全局的二荷盒和无关。

给定不同的正中心 $x_j$，$1\le j\le m$，按 $s(x_j)$ 非减排列，正整数荷为 $d_j$。负端有 $k$ 个二荷 $u_i$ 和四个普通标签 $z_l$，允许普通标签相互重合。假设

* $\sum_j d_j=2k+4$。所有点在合格半径上。各 $u_i$ 在[径向偶极层](tower.md)上，即 $R_i\le s(u_i)\le 2R_i$，层表具有上述分隔。
* 每枚 $u_i$ 与所有其它点，及每个 $x_j$ 与 $z_l$，满足 $r(x,y)\ge c_0\max(s(x),s(y))$，其中 $c_0>0$ 固定。四个 $z_l$ 的半径均在 $[R,2R]$，所有其它点的半径不超过 $R$。
* $R_i$ 均大于一个只依赖模型与 $c_0$ 的固定常数。

取 $l_j=\min_{h<j}r(x_h,x_j)$，则
$$
 \boxed{\begin{aligned}
    & C\left(\sum_j d_j x_j-2\sum_i u_i-\sum_{l=1}^4 z_l\right)\\
    &\quad\le C_*^{1+k}\frac{A_R^4}{V_R^3}
       \prod_{i=1}^k\frac{A_i^2}{\Theta_i V_i^2}
       \prod_{j=2}^m V_{l_j}
       \prod_{j=1}^m\left(\frac{V_{x_j}}{\Theta_{x_j}}\right)^{d_j-1}.
 \end{aligned}}                                                     \tag{1}
$$
下标 $i$ 用层半径 $R_i$，下标为点时取其半径，$l_j$ 为实际距离。$C_*$ 仅依赖模型及 $c_0$。其中 $V_{l_j}$ 还可换为
$V_{x_j}\min(1,\Lambda_{l_j}/\Lambda_{x_j})$。

## 选辅助端

以 $c_0/4$ 为分离常数，在[重合端比较](active.md)中固定足够小的 $\epsilon$。可找常数 $c_1>0$，每层一个 $s(v_i)=s(u_i)$ 的点，使
$$
        c_1 R_i\le r(u_i,v_i)\le c_0 R_i/8,\qquad
        W_i=G_{u_i v_i}\ge A_i/\epsilon .
$$
事实上，选 $\delta\ll c_0$ 充分小，由滑动红外及层的合格性，$a_{\lfloor\delta R_i\rfloor}\gtrsim A_i/\delta$。按[普通历史 (1)](slope.md)，选 $\delta'\ll\delta$，则 $X_{\lfloor\delta' R_i\rfloor}\le X_{\lfloor\delta R_i\rfloor}/2$。
由轴向位置比较，$g(\lfloor\delta' R_i\rfloor)\gtrsim A_i/\delta$，其中这个常数不依赖所选两个比例。沿保留最大绝对值的一根坐标以外的一轴移动这段距离，选保持半径不变的一向，得所需的 $v_i$。这里只须各 $R_i$ 超过固定格数。

写 $I$ 为全表，$D_s=D(s),\widehat D_s=\widehat D(s)$，下标仍可为点。$\alpha_I$ 如[重合端比较](active.md)。对负源表
$$
     \mathcal A=(z_1,\ldots,z_4,(u_i,v_i)_{i\in I})
$$
取权 $\omega_a=\alpha_I(a)V_a/A_a$。每个位置允许出现多个形式标签。以 $-\omega^n$ 表示乘入 $(\sum_{a\in\mathcal A}\omega_a\bar z_a)^n$，其中 $\bar z_a$ 是点 $a$ 的共轭圆自旋。

## 倾斜后的两次求和

对任一正中心 $p$ 与负源标签 $a$，
$$
            V_a H_I(p,a)/A_a\lesssim D_p V_a/D_a .                \tag{2}
$$
若 $s(a)\ge s(p)$，两者相等。反之只须用
$$
          \frac{A_p}{A_a}\frac{D_a\widehat D_a}{D_p\widehat D_p}
                    \lesssim(s(a)/s(p))^{1/2},
$$
见[经过一层的比较 (3)](span.md#经过一层的两点比)。又对 $s\le t$，由[传递比 (2)](factor.md)，
$$
                  D_s/D_t,\ D_t/D_s\lesssim(\Lambda_t/\Lambda_s)^\eta.
$$
由 $\Lambda$ 的层间分隔、$D_R=1$ 和 $1/2>\eta$，对 $a$ 求和有 $\sum V_a/D_a\lesssim V_R$。只取一个 $z_l$ 又有 $\omega_{z_l}K_I(p,z_l)\asymp D_p V_R$。用[重合端的一腿比较 (1)](active.md)得
$$
                    C_I(p-\omega)\asymp D_p V_R.                  \tag{3}
$$

若 $p,q$ 是任意两个正中心，$s(p)\le s(q)$，允许 $p=q$，则
$$
     \frac{C_I(p+q-\omega^2)}{C_I(p-\omega)}
                        \lesssim V_q\sigma(\{p,q\}).                \tag{4}
$$
确实，用[重合端的两腿比较 (1)](active.md)，对负源两端按 $s(a)\le s(b)$ 求和。径向间隙给
$$
       B_I(E)\lesssim
          \min(1,(\Lambda_q/\Lambda_a)^{1-\eta}).
$$
分别对两条腿用 (2)，先将 $b$ 放宽到全源表，至多付 $\sum V_b/D_b\lesssim V_R$。由 (3)，所余只须
$$
     \sum_a \frac{D_q}{D_a} V_a\,
                  \min(1,(\Lambda_q/\Lambda_a)^{1-\eta})
                      \lesssim V_q .
$$
在 $\Lambda_a\le\Lambda_q$ 的部分逐项比 $V_q$ 多一个 $(\Lambda_a/\Lambda_q)^{1/2-\eta}$，另一部分多 $(\Lambda_q/\Lambda_a)^{1/2-2\eta}$。两段都可和。这是允许任意多层的原因。

## 同号微分

设 $S$ 是正标签多重集，令
$$
   c(S)=\frac1{|S|!} C_I\left(\sum_{p\in S}p-\omega^{|S|}\right).
$$
用[固定背景的同号稳定性](../axis/pair.md#同号稳定性与系数)及[同号比 (3)](../axis/shift.md#反号源固定后的同号比)，如[逐树边比较](forest.md#对每条树边使用一次同号比较)，
$$
          c(S+q)/c(S)\le c(\{p,q\})/c(\{p\})\qquad(p\in S).
$$
按 $x_j$ 顺序安放全部标签。首枚用 (3)，至多付 $C^{1+k} V_R$。每个新位置取最近的旧点作 $p$，用 (4) 付
$$
      C V_{x_j}\min(1,\Lambda_{l_j}/\Lambda_{x_j})\le C V_{l_j}.
$$
同一位置的后续标签取 $p=q$，每枚至多付 $C V_{x_j}/\Theta_{x_j}$。

最后将全部 $2k+4$ 个形式负标签各取一次。所有排列都给同一项，正好消去 $c(S)$ 中的阶乘。乘回
$C(P_I)\le C^k\prod_i W_i$，再除以
$$
      \prod_{a\in\mathcal A}\omega_a\asymp_{C^{1+k}}
                    \frac{V_R^4}{A_R^4}\prod_i
                           \frac{\Theta_i W_i V_i^2}{A_i^2},
$$
即得 (1)。这里 $\asymp_{C^{1+k}}$ 表示两方向常数不超过固定常数的 $1+k$ 次幂。
