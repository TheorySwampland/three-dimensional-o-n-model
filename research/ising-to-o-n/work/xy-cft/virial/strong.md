# 穿层四腿的真二荷延拓与较短辅助端

**研究推导，待复核。** 沿用[单段延拓](chain.md)的临界自由 XY、$U,\lambda=3/4,J,E,S,W_{\rm near}$，以及[局部密度费用](price.md)的标记表 $u_i$、半径 $R_i$、距离 $d_i$、局部费用 $e_i,m_i$。取 $\kappa=24,\eta=1/32,\beta_0=2^\eta$。置
$$
     k_i=k(R_i),\qquad
     Q_t=\max(1,U_t/\widetilde\Theta_t),\qquad
     Z_i=m_i e_i H_{R_i}.
$$
$H$ 是[局部对数损失 (3)](signal.md#实际两个方向的版本)。这里 $k_i$ 是前一真二荷纪录而非人为截短的辅助端半径。

## 辅助端的尺度

取充分小的固定 $\epsilon>0$ 和足够大的固定模型常数 $C_1,D_1$，令
$$
          \epsilon_i=\frac{\epsilon}{m_i e_i^{4\kappa} Q_{R_i}^\lambda},
           \qquad  r_i=\frac{\epsilon k_i}{C_1 Z_i^{D_1}}.
$$
当 $r_i\ge 2$，取不超过 $r_i$ 的最大二幂 $m$，令 $s_i$ 为达到 $A_m$ 的二进距离。在与 $u_i$ 同一径向半径上沿一根坐标移动 $s_i$ 得到 $v_i$。有
$$
   s_i\le c\,l_{d_i},\qquad
   W_i=G_{v_i u_i}\gtrsim \epsilon_i^{-1} A_{l_{d_i}},\qquad
   \Theta_{s_i}\gtrsim_\epsilon Z_i^{-C}\Theta_{k_i}.                \tag{1}
$$

确实由[有效荷比 (1)](effective.md)，
$$
      R_i/l_{d_i}\lesssim e_i^{3/2}H_{R_i}^2,\qquad
      Q_{R_i}\lesssim H_{R_i}^{2(\rho-1)} U_{R_i}/\Theta_{R_i}.
$$
所以第一项可取任意小的固定 $c$。又由[前一二荷纪录 (2)](chain.md)及滑动红外，
$$
 \begin{aligned}
 W_i&\gtrsim A_m\gtrsim(k_i/r_i) A_{k_i}\\
    &\gtrsim \epsilon^{-1} Z_i^{D_1}
              (R_i/k_i)^{\rho-1}(U_{R_i}/\Theta_{R_i}) A_{R_i}.
 \end{aligned}
$$
用 $A_{l_{d_i}}\lesssim (R_i/l_{d_i})^\rho A_{R_i}$ 及 $U_{R_i}/\Theta_{R_i}\gtrsim1$，得到第二项。第三项用 $\Theta_{s_i}\asymp\Theta_m$ 及 $\Theta_{k_i}/\Theta_m\lesssim(k_i/m)^{\rho-1}$。$r_i<2$ 时不设偶极，仍有 $\Theta_{k_i}\lesssim_\epsilon Z_i^C$。

取任意已设偶极的子表 $I$，用原先的外点约定，有
$$
      \frac{K_{I\setminus\{i\}}(x,u_i) K_{I\setminus\{i\}}(v_i,y)}
       {K_{I\setminus\{i\}}(x,y)K_{I\setminus\{i\}}(v_i,u_i)}
                     \lesssim \epsilon_i\chi_i(x,y),                \tag{2}
$$
以及[传递因子 (2)](price.md)的上、下界，指数用新的 $\eta$。其证明仅用 $s_i\le c\, l_{d_i}$、$W_i$ 的下界、$\epsilon_i\le \epsilon/(m_i e_i^{4\kappa})$ 和各层端点半径相同。具体地，(1) 的前两项仍保证
$G_{xv_i}\asymp G_{xu_i}$ 和[真空比 (5)](price.md#选短偶极)采用新的 $\epsilon_i$。原[同步归纳](price.md#同步归纳中的改动)和[共同分母](price.md#如何选共同分母)逐步适用，不用 (1) 最后一项。若需再减小 $\epsilon$，上述所有比较除标有下标 $\epsilon$ 的两项外均有统一常数。

## 径向间隙的较强形式

以 $P,N$ 表示外点构成的正、负标签对。置
$$
       \mathcal J_I(E)=\beta_0^{\sum_{i\in I:R_i\in E}1/m_i}J(E),
                \qquad \mathcal J_I(\varnothing)=1 .
$$
有
$$
 \boxed{\quad
       F_I(P;N)\lesssim M_I(P,N) S(P) S(N)
                         \mathcal J_I(E)\,W_{\rm near}(P,N).
       \quad}                                                       \tag{3}
$$
特别地，若 $E=(h,l)$，则
$$
       \mathcal J_I(E)\lesssim\min(1,U_h/\widetilde\Theta_l)^\lambda
                      (\Lambda_h/\Lambda_l)^{1-\lambda-\eta}.       \tag{4}
$$

空表由[两对径向四腿 (4)](chain.md#径向间隙)。用 (2) 后，可单独对 (3) 的表长归纳。共同分母仍按[邻近费用的选择 (7)](price.md#如何选共同分母)。说明间隙变化时所有需更改的系数。

* 当 $R_i$ 在间隙 $E=(h,l)$ 内且 $l>4h$，令 $I'=I\setminus\{i\}$。两个新间隙为 $(h,R_i),(R_i,l)$，分点上退掉一层。因
  $$
       \min(1,U_h/\widetilde\Theta_{R_i})
         \min(1,U_{R_i}/\widetilde\Theta_l)
                \le Q_{R_i}\min(1,U_h/\widetilde\Theta_l),
  $$
  两个 $\mathcal J_{I'}$ 的乘积至多
  $\beta_0^{-1/m_i} Q_{R_i}^\lambda\mathcal J_I(E)$。因此[换向误差 (5)](span.md#换向后的两个新间隙)中，$\epsilon_i$ 乘近端费用 $C e_i^{4\kappa}$ 再乘新增的 $Q_{R_i}^\lambda$，正好仍至多 $C\epsilon/m_i$。主项仍缩小 $\beta_0^{1/m_i}$ 倍，归纳常数可照取。
* 单端尾部增长时，原间隙若非空，总有一个新间隙覆盖它。若 $(h',l')\supset(h,l)$，则
  $$
     \mathcal J_{I'}(h',l')\lesssim \mathcal J_I(h,l)
       \left(\frac{\Lambda_{h'}\Lambda_l}
                     {\Lambda_h\Lambda_{l'}}\right)^{1-\lambda-\eta}.
  $$
  因为 $U$ 单调，$\widetilde\Theta$ 准单调，两部分新增层的总权至多是新增 $\Lambda$ 比的对数加固定常数。另一个子间隙按 (4) 至多常数。若原间隙为空，则只用 (4)。故原证明中尾部按 $\Lambda$ 求和的指数从 $1-\eta$ 改为 $1-\lambda-\eta>0$ 即可。固定分母的段上仍使用 (2) 所得的传递。
* 中央组若两内半径相差至多四倍，原 $\mathcal J$ 可比于一，因为 $U_h\gtrsim\Theta_h$。否则在间隙非空时只剩端点层，每次替换后至少一段仍覆盖原间隙。间隙为空而中央两半径相差超过四倍时，两对各自分开，仍用背景 Wick。

这证明 (3)。此处 $1-\lambda-\eta$ 是保留用于后续按壳求和的指数。

## 消去活动标记

在[任意阶估计的归一](unrestricted.md#负标签的局部归一)中，将活动二荷的
$\alpha_{u_i}$ 换成 $\Theta_{k_i}$，仍令 $\alpha_{v_i}=W_i$。普通腿不变。所有标签 $a$ 的 $Z_a$ 取 $m(a)e(a)H_{s(a)}$，$v_i$ 沿用 $u_i$ 的值。则[该文 (3)](unrestricted.md)的两个上界成立，其中两腿上界的
$\sigma(P)B_I(E)$ 改为 $S(P)\mathcal J_I(E)$。

确实在[近异号配对的递推 (4)](unrestricted.md#证明重合端比较)中，空表主项用[接近的异号腿](effective.md#分离的两点与辅助端)同一无限臂三角。只需
$$
          \frac{P(v_i-u_i)}{W_i}\lesssim
                       \frac1{\Theta_{s_i}}\lesssim_\epsilon
                         Z_i^C/\Theta_{k_i},\qquad
          \frac{P(x-u_i)}{G_{xu_i}}\lesssim
                 \frac1{\widetilde\Theta_{d_i}}
                      \lesssim Z_i^C/\Theta_{k_i}
$$
于 $r(x,u_i)\ge d_i/32$，此处 $P(\cdot)$ 表单臂一访。首式由 $s_i$ 达到普通包络及 (1)，次式由定向两端、$k_i\le R_i$ 与[有效半径 (1)](effective.md)。递推误差仍用 (2)，跨层间隙按 (4) 求和。重合负端的 $1/\widetilde\Theta_{R_i}$ 至多为 $C Z_i^C/\Theta_{k_i}$，新间隙覆盖旧间隙的比较已在上面给出。这恰是消去重合端及一枚、两枚活动标签所需的全部改动。
