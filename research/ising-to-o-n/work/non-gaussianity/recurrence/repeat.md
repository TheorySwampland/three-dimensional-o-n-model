# 一次倾斜同时试验多个内层

**研究推导，待复核。** 三维临界自由 XY。沿用[半盒换端](displace.md)和[一波筛选](../returnmark/step.md#短段的规则和结论)的入盒和普通桥记号。这里不用二荷和磁 Wick 条件。新波只抽一次，先用真实步列在各内层寻找一对合适的位置，选出后再读该波。

## 一段的结论

设外胞 $C$ 边长 $S$，取旧高度 $F_0$，$L=|\nabla F_0(c_C)|>0,\ e=\nabla F_0(c_C)/L$。给定[独立一波](../height/normal.md#一串高度函数和每一层的新法向)
$$
 F= F_0\circ\phi,\qquad \phi(x)=x+\theta S V(x/S),
$$
即 $V^i(t)=\sum_{j=1}^3(A_{ij}\sin t_j+B_{ij}\cos t_j)$，各系数独立均匀于 $[-1,1]$。设
$$
         \sup_{x\in c_C+Q_{2S}}
          |\nabla F_0(x)-Le|\le\varepsilon_0\theta L                 \tag{1}
$$
其中 $\varepsilon_0>0$ 是充分小的绝对常数。取 $0<\theta\le\theta_0$，$\theta_0$ 亦为充分小绝对常数。

给定放大系数 $K$ 及高度容差 $A$，在边长 $r=2^{-k_0}S$ 的子胞 $D$ 处仍用原记录
$$
 E_D=\{F(z)\le F(c_D)+ArL
     \text{ 对 }\tau_D\text{ 以前全部在 }c_C+Q_{8S}\text{ 的步列位置 }z\}.
$$
存在**绝对**常数 $c_0>0$。对每个固定 $\kappa>0$ 和上述 $\theta,K,A$，可取有限 $l,m$，使有以下断言。在 $[0,k_0-l]$ 中有 $m$ 个整数
$$
  0=j_1<j_2<\cdots<j_m,\qquad
  j_{i+1}-j_i\ge l,\qquad
  g_{s_i}\ge\kappa X_{s_i}/s_i^3,\qquad s_i=2^{-j_i}S.               \tag{2}
$$
则对 $s_m$ 充分大，在任一满足未动条件的入盒记录后都有
$$
 \boxed{\quad
     \mathbb E_C\big[\lambda+(1-\lambda)\mathbf1_{E_{D(b)}}\big]
                         \le2^{-c_0}\qquad(0\le\lambda\le1/2).
 \quad}                                                             \tag{3}
$$
$\mathbb E_C$ 是给定旧资料以 $C$ 中终点等权求和的普通桥概率期望，再平均本段的独立波。特别可先取 $\theta$ 任意小，再取 $l,m$ 和 $k_0$。固定正利得没有与 $\theta$ 同时缩小。

## 先在步列上选位置

先不读新波。取 $\alpha=c_*\theta$，$c_*>0$ 为稍后指定的小绝对常数。在每个 $s_i$，以当前胞 $C_i=C_i(b)$ 和其边长 $2^{-l}s_i$ 的子胞 $D_i=D_i(b)$，用同一个 $e$ 做[横向试验 (2)](displace.md#几何事件)。记事件为 $B_i$。$l$ 达到该页的门槛后，还可以再增大，由该页证明 $p=p(\alpha,\kappa)$ 不受影响。

对于 $h<i$，$B_h$ 在 $\tau_{D_h}$ 已能判断。给定 $C_i$，$C_h,D_h$ 均已确定，并且 $\tau_{D_h}\le\tau_{C_i}$。因而在尚未成功的路径中，按 $C_i$ 分组停在 $\tau_{C_i}$，历史限制不使用 $C_i$ 内的精确终点。在每条保留下来的前缀之后，终点及余路仍按[首次入步后的分解](../height/stop.md#层层记录首次入盒恢复任一层的内区探针)由 $C_i$ 内终点等权的余图实验给出。全图起初只要求 $C$ 的放大盒内部未动，后代所需条件由嵌套和第一次入步给出。于是
$$
            \mathbb P_C\{\text{未发生任何 }B_i\}\le (1-p)^m .
$$
固定 $m$ 使右侧至多 $1/2$。若有成功，取第一个 $i$ 并选一个合格的步列位置 $z$，仍不使用新波。

## 同一波有固定概率逆转次序

写 $D=D(b)$ 为整段最后的胞。由于 $D\subset D_i$，该 $z$ 早于 $\tau_D$。令 $w=z-c_D$，由 $|c_D-c_{D_i}|\le\sqrt3\,2^{-l}s_i$，增大 $l$ 可得
$$
      s_i/32\le |w|\le\sqrt3\,s_i,\qquad e\cdot w\ge-2\alpha s_i .
                                                                    \tag{4}
$$
在已知的这两个位置上，有绝对常数 $b_0,p_0>0$ 使
$$
 \Pr\{\, S e\cdot[V(z/S)-V(c_D/S)]\ge b_0|w|\,\}\ge p_0 .           \tag{5}
$$
确实左边括号内的随机量关于零对称，绝对值至多 $C|w|$。其方差是
$$
                (4S^2/3)\sum_j\sin^2(w_j/(2S))\gtrsim |w|^2 ,
$$
因为两位置都在 $C$，故 $|w_j|\le S$。这证明 (5)，不依赖所选层在本段中的深度。

由 (1)，在 (5) 事件上
$$
 \frac{F(z)-F(c_D)}L
            \ge -2\alpha s_i+
                     \theta (b_0-C\varepsilon_0)|w| .
$$
这里将 $F_0$ 在两个新位置之间沿线段积分，$\phi$ 的 Lipschitz 常数一致有界，故误差按 $|w|$ 支付。先取 $\varepsilon_0,c_*$ 充分小，按 (4) 即得右端至少 $c\theta s_i$。再要求 $A2^{-l}<c\theta$，便超过 $Ar$。该点位于 $C_i\subset C$，所以 $E_D$ 不成立。

总失败概率至少 $p_0/2$，取 $c_0=-\log_2(1-p_0/4)$ 即得 (3)。所有中间 $B_i$ 只是本段估计中的试验，实际乘在路径上的只有整段的一个权。因此[追溯较早的入步](../growth/stop.md#长段开始时的局部恢复)时无需按内层次数增加费用。
