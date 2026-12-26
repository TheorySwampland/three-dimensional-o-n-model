# 折叠后对齐坐标与带场横向四点

**研究推导，待复核。** 在有限铁磁 XY 图中，非负纵场下的横向四阶累积量可以为正，见[两点反例](../../large-charge/defect.md#为什么需要减去背景)。这里把正部控制到另一对的横向核乘上两枚局部磁化。证明来自[一次折叠](../../ising-iii/vector.md#一次折叠的正性)之后对圆方向作第二次配对。它还给出不同实场方向下的协方差比较。

## 四点估计

取 $s_i=(X_i,Y_i)=p_i(\cos\theta_i,\sin\theta_i)$，$p_i\ge0$ 固定，边权 $\exp(J_{ij}s_i\cdot s_j)$，$J_{ij}\ge0$。外场权为 $\exp(\sum_i h_i X_i)$，$h_i\ge0$。写
$$
      K(a,b)=\langle Y_aY_b\rangle_h,\qquad m_i=\langle X_i\rangle_h .
$$
以下各个外标可为单点或任意非负权。设
$$
        \kappa=\langle Y_aY_bY_iY_j\rangle_h
              -K(a,b)K(i,j)-K(a,i)K(b,j)-K(a,j)K(b,i).
$$
则任意四标均满足
$$
     \boxed{\quad -2K(a,b)K(i,j)\le\kappa
                        \le 4K(a,b)m_i m_j .\quad}                   \tag{1}
$$
允许任意置换。特别是 $a,b$ 两端受场严重屏蔽，$i,j$ 在弱场窗中时，右边仍保留真实 $K(a,b)$。没有用其零场上界支付此腿。

## 先折叠后配方向

取独立同律的 $s,s'$。设 $R$ 为顺时针直角旋转，置
$$
        U=(s+s')/2,\qquad V=R(s-s')/2.
$$
由[折叠的坐标表示](../../ising-iii/vector.md#一次折叠的正性)，给定半径后 $U_l=r_l n_l$、$V_l=\sigma_l t_l n_l$，$r_l,t_l\ge0$，先验下 $n_l$ 为独立均匀圆方向，$\sigma_l$ 为独立公平符号。边和场的指数变成
$$
       2\sum_{kl} J_{kl}(U_k\cdot U_l+V_k\cdot V_l)
                              +2\sum_l h_l U_l^1 .
$$
给定半径先把指数展开，但每个内积暂时不按坐标拆开。求和 $\sigma$ 只会使一项为零或保留它，剩下的系数非负。此后每条边只给 $n_k\cdot n_l$。把这些圆方向按[单色配对](../../os/cluster.md)在各点积分，每个闭圈给因子二，每条开路给两端外标签方向的内积，所有配对系数非负。于是对任何坐标外腿的乘积，全改成第一坐标只会增加期望。原来来自 $h$ 的场腿一律为第一坐标。换坐标没有改变任何外腿的 $U,V$ 类型及其径向系数。有限图上上述展开绝对收敛。

令 $\delta Y=Y-Y'$，$\Sigma Y=Y+Y'$，$\Sigma X=X+X'$。因 $\delta Y=2V^1$，得到
$$
 0\le\langle\delta Y_a\delta Y_b\Sigma Y_i\Sigma Y_j\rangle
          \le\langle\delta Y_a\delta Y_b\Sigma X_i\Sigma X_j\rangle .
                                                                    \tag{2}
$$
左中式除以二等于 $\kappa+2K(a,b)K(i,j)$。最右式除以二等于
$$
  \langle Y_aY_bX_iX_j\rangle_h + K(a,b)\langle X_iX_j\rangle_h
       +m_i\langle Y_aY_b X_j\rangle_h
       +m_j\langle Y_aY_b X_i\rangle_h .
$$
由[抽去横向路](vacuum.md#记号与抽路)，剩下的纵向读数在逐点振幅只减的余图上取期望，所以第一项不超过 $K(a,b)\langle X_iX_j\rangle_h$，最后两项之和不超过 $2K(a,b)m_i m_j$。这里用纵向同色正矩随边及纵场增加而不减，由 Ginibre，先把各余振幅吸入边、场与读数。再用 $\langle X_iX_j\rangle_h\le K(i,j)+m_i m_j$，即得 (1)。

## 任意实向场的协方差

记任意实平面向量场 $H$ 的配分为 $Z(H)$，外场作用为 $\sum_i H_i\cdot s_i$。令 $H_i=\sum_\alpha g_i^\alpha n_i^\alpha$，各 $g_i^\alpha\ge0$，$n_i^\alpha$ 为任意单位向量，置 $l_i=\sum_\alpha g_i^\alpha$。$Z(l)$ 与 $K_l$ 均指全体场沿第一轴。对任意单位读数方向 $u,v$ 有
$$
 \boxed{\quad
    \left|\operatorname{Cov}_{H}(u\cdot s_a,v\cdot s_b)\right|
         \le \left(\frac{Z(l)}{Z(H)}\right)^2 K_l(a,b).
   \quad}                                                           \tag{3}
$$
事实上协方差是两枚差变量乘积的期望除以二。用上节的配对，每条开路的两端现在来自场的各个方向或旋转后的差变量方向，内积绝对值至多一。把这些方向全对齐到第一轴，便得到纵场下的两枚横向差变量。比较未归一积分恰给 (3)。特别可取 $l_i=|H_i|$。若每点把若干叠加场分开，允许把它们的系数和作为 $l_i$。

例如加上非负第二轴场 $w$，$H_i=(h_i,w_i)$。令 $T=h^{\mathsf T}K_{h+w}w$。由[相对角压强 (1)](../../lee/phase/angle.md#定理)，
$$
  \left|\operatorname{Cov}_{(h,w)}(u\cdot s_a,v\cdot s_b)\right|
      \le 2^{4T}K_{h+w}(a,b)
      \le 2^{\,4\sum_i w_i m_i} K_h(a,b).                            \tag{4}
$$
末式用横向核随非负纵场下降及 $K_h h=m$。该代价只看两场间的角响应，不需要控制新场的自方差。式 (1) 是直接逐项取两枚新腿所得，比单独对 (4) 求导保留了更多项。
