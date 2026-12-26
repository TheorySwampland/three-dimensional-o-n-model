# 一枚局部正场的微分控制真实停留时间

**原格推导，待复核。** 三维最近邻铁磁 XY 在 $\beta_\chi$，用[薄壳](collar.md)的原格图、全格单位 $a_r,b_r,\Gamma_r,H_r$、非负纵场 $h$ 与真实横向路 $\mu_h$。记 $K_h=\mu_h(1)$，两枚横端权固定。可在 $K_h$ 很小时使用下列式子，不支付接通概率的任何小幂。

## 结论

有充分大的固定 $L$ 和固定 $0<\rho<1$。设 $r$ 充分大，$Q_{Lr}(z)$ 完整，其中 $0\le h_i\le \rho H_r$，两端权在该盒外。置 $J=Q_r(z)$，$Q=Q_{10r}(z)$，$f=\operatorname{unif}Q$，$w=f/a_r$，$\mathcal P(D)=\{\text{访问 }D\}$。对 $0<t\le1$ 且 $tw\le h$，
$$
 \boxed{\qquad
       -\left.\frac{d}{ds} K_{h+sw}\right|_{s=0}
          \ \gtrsim\ \frac{K_{h-tw}-K_h}{t}
          \ \gtrsim\ t\mu_h(\mathcal P(J))
          \ \asymp\ \frac{t}{\Gamma_r}\int T_Q\,d\mu_h .
          \qquad}                                                   \tag{1}
$$
不要求各处预加弱场都来自同一个窗。重要的是被微分的场本身已包含 $tw$。

## 一访在固定倍率内的比较

先在零场删弱图用 $B=Q_{40r}(z)$，$s=80r+1$。普通桥 $\mu$ 用复单位，固定两外端 $x,y$。记
$$
      h_i^*=C(2i-x-y),\qquad
        H_B=(2\Gamma_s)^{-1}\sum_{i\in B}h_i^*
                     =\int T_B/\Gamma_s\,d\mu .
$$
这里 $C$ 是当前图的荷矩，包含端点振幅。断言
$$
                     h_i^*\ge c b_s H_B\qquad(i\in B).              \tag{2}
$$
说明[共同标记的单点下界 (1)](../wire/root.md#结论)在这里的原格输入。只用其中的零场部分，两个外端均不在所用格块内。

* 由[同盒亏损](../aperture/drift.md)及[真二荷增长 (2)](../aperture/interval.md)，存在 $\gamma>0$ 使 $b_l/b_s\lesssim(s/l)^{3/2-\gamma}$ 于 $1\le l\le s$。记 $V_l=l^3b_l^2$，故 $V_l/V_s\lesssim(l/s)^{2\gamma}$，$g_s=a_s^2\asymp X_s/s^3$，所有半径都可作二荷近纪录。
* 对距 $i$ 为固定倍数 $s$ 的 $v\in B$，当前图有 $C(2i-2v)\asymp b_s^2$。下界沿用[有限盒反射](../wire/root.md#局部二荷下界)，所需留在大盒内的三点 $C(2i-u-w)\gtrsim b_sg_s$ 由[去掉出大盒的部分](../column/history.md#两根外腿的一访与时间)给出。所选两普通点与标点的三个小块可以先取在该反射证明指定的分离位置。上界用补满全格与[位置比较](../../switch/visit/macro.md)。
* 因而对任一 $v\in B$，可用[两条重配开迹 (3)–(4)](../wire/root.md#两条重配开迹的共同标记)。在距 $v$ 至少 $c_*s$ 的格块中，对边长 $l$ 的子块计 $m$ 枚互距至少 $l/L'$ 的标记，$m$ 为充分大奇数。第二份荷表的上界为 $C b_s b_l^m$，由[各自按最近距离计费 (2)](../row.md)。第一份在子块内求和至多为
  $$
             C H_B(s/l)^{12}\Gamma_l^m
              \min\{1,\delta(s/l)^3\}^{m-4},
  $$
  $\delta=|E|/|B|$，$E$ 是允许标记的子集。用[双弱端的分离项 (3)](../../non-gaussianity/fourarm/pair.md#同时交换两枚弱端)取 $e=0$ 及[稀疏集求和](../../non-gaussianity/fourarm/sparse.md)。这里每个 $l$ 自身都合格，故可以用实际 $g_l,b_l$。双弱端的二次矩与双窗均值都由 $H_B$ 控制，见[普通历史下的合并 (4)–(5)](../column/history.md#两根外腿的一访与时间)，该处用过的全部比值由上述增长给出。取 $0<3\zeta<2\gamma$，$(2\gamma-3\zeta)m>15$ 且 $\zeta m<m-4$。相乘后正是[共同访问的分格 (5)–(7)](../wire/root.md#两个尺度的分离项)所需量，$V_l/V_s$ 的幂为 $2\gamma$。该递推先给 $\sum_E h_i^*\lesssim\delta^\zeta\sum_B h_i^*$，再对任意 $v$ 去掉它附近的小固定比例盒，用其余格块给 (2)。

现在[薄壳的一访和二次矩](collar.md#一座小盒上的时间代价)给 $\mu(\mathcal P(Q))\lesssim H_B$ 及 $\int (T_B/\Gamma_s)^2\,d\mu\lesssim H_B$。由 (2) 求和，
$$
 H_B\ \lesssim\ \int T_J/\Gamma_r\,d\mu
          \ \lesssim\ \sqrt{\mu(\mathcal P(J)) H_B}.
$$
所以 $\mu(\mathcal P(J)),\mu(\mathcal P(Q)),\int T_Q/\Gamma_r\,d\mu$ 三者可比。对任意局部场上盖 $h_i\le H_r$，取固定充分大的完整倍数，由[完整格块的保护 (3)–(4)](../wire/field.md#完整格块的保护)逐一转回真实横路。所需保护常数同[时间代价 (5)](collar.md#一座小盒上的时间代价)取零远处指数，保持 $B$ 连同用于 (2) 的固定倍数邻域未动。故
$$
       \mu_h(\mathcal P(Q))\asymp\mu_h(\mathcal P(J))
                    \asymp\int T_Q/\Gamma_r\,d\mu_h .               \tag{3}
$$
常数在随后缩小场上盖时保持不变。

## 吸收放大窗误差

在场 $h-tw$ 用[一枚剂量的原格比较 (8)](../twoleg/annulus.md#同一份场路上的一枚剂量)，得到
$$
     \mu_{h-tw}(\mathcal P(J))
       \le C_\theta t^{-2}(K_{h-tw}-K_h)
                        +\theta\mu_{h-tw}(\mathcal P(Q)).
$$
先按 (3) 取 $\theta$，使末项至多为首窗命中的一半。再固定 $L$ 充分大、$\rho$ 充分小，保证 $h-tw$ 满足该比较所需的磁化门槛。具体地，对 $i\in Q$，由[全正一臂和局部响应](../screening/layer.md#一枚窗的剂量)有
$$
           m_h(i)\lesssim a_{\lfloor Lr/2\rfloor}
                              +\rho H_r X_{Lr}
                    \le(C L^{-1/2}+ C_L\rho)a_r .
$$
首项用滑动红外及 $g_r\asymp X_r/r^3$，还可使右侧至多 $a_r/2$。吸收后用[指定横路逐路单调](layer.md#在一层内逐窗加场)，取得 (1) 的第二个下界。这个步骤没有要求在其它格胞有相同的纵场。

## 把增量换到已有场的导数

令 $h_0=h-tw$。固定一份横路及其绝对时间，剩余振幅为 $p$。写
$$
   D(s)=\langle e^{sX_w}\rangle_{h_0},\quad
   D_p(s)=\langle e^{sX_w^p}\rangle_{p,h_0},\quad
            X_w^p=\sum_i w_i p_i\cos\theta_i .
$$
由零阶起的[同向场展开](../wire/dose.md#新增的同向场)，$D-D_p$ 在零点的常数项为零，其余系数逐个非负。故 $t(D-D_p)'(t)\ge D(t)-D_p(t)$。且
$tD'_p(t)/D_p(t)=t m_h^p(f)/a_r\le1/2$，用 Ginibre 和上节的初图磁化。所以
$$
    t\,\left(\log\frac D{D_p}\right)'(t)
      \ge\left(1-t\frac{D'_p(t)}{D_p(t)}\right)
                                   \frac{D(t)-D_p(t)}{D(t)} .
$$
还须保留当前横路相对于 $h_0$ 图的权 $D_p(t)/D(t)$。该权至少为 $e^{-1/2}$，因为 $D_p(t)\ge1$，$\log D(t)\le t m_h(f)/a_r\le1/2$。将上式按当前横路积分，左侧是 $-t\,\partial_s K_{h+sw}|_{s=0}$，右侧至少为 $e^{-1/2}(K_{h_0}-K_h)/2$。微分与积分的交换在有限图直接由 $2\sum_i w_i$ 控制对数导数。至此证完 (1)。
