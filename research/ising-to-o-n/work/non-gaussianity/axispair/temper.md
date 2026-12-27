# 末图旧点响应若消失，对数损失要付很大的响应比

**研究推导，待复核。** 采用[弱桥的一枚旧位置](aged.md#保留当前旧点响应的小值)的有限零场三、四分量图及 $q,W,f$ 规范，$G=V_q$，记 $p_i=G(i,f)$，$K_q(i,x)=\langle z_i^2\bar z_x^2\rangle_q$。对 $t<r$，写
$$
    x=I_t,\qquad i=I_r,\qquad Q=q_r,\qquad
    P_r=V_Q(x,f),\qquad h_r=V_Q(i,f),\qquad
    d_r\log P_r=\frac{d_rP_r}{P_r}.
$$
最后一式微分时固定 $t$ 和 $x$。初始零半径删点，路径实际所用各点在读完以后仍有正半径，故两响应均正。

## 约去未读臂

原始时间单位下，对任意确定的非负数表 $c(x,i)$ 有
$$
 \boxed{\quad
      \int d\mu^q_{W,f}\int dt\int_{r>t}
               c(x,i)\,\frac{P_r}{h_r}\,|d_r\log P_r|
      \ \lesssim\ \sum_{x,i}c(x,i)\,
                     \frac{G(W,x) p_i K_q(i,x)}{q_i^2} .
       \quad}                                                       \tag{1}
$$
这是[旧点接回 (3)](aged.md#先接回带时间的两段)中只留第一项。即在 $x,i$ 切开，未读段质量 $h_r$ 与分母相消。把 $W\to x$ 放在补块，$x\to i$ 与 $B_i^Q(x,f)$ 在角平面合成 $z_i^3\bar z_x^2\bar z_f$。逆余量仍按同一证明处理。这一步允许 $x=i$。

## 距离的正幂

再取三维最近邻球面、偶周期磁化率端点同温周期热力学极限，W、宽二荷纪录与向外条件，取合格初表 $q$ 和 $V_q(W,f)=1$。$f$ 是非负光滑磁窗，$K$ 为其正集内紧盒。设
$$
  \liminf_s b_s/g_s>0,\qquad
  V_{\mathbf1}(0,y)\lesssim_\epsilon(1+|y|_\infty)^{-\lambda+\epsilon}
                     \quad\text{每个 }\epsilon>0,\qquad
                  \tfrac32<\lambda<2 .
$$
这里点态衰减只用在原周期极限。例如普通盒和上指数 $9/8$ 时可用 $\lambda=15/8$，由[逐点比较](../../continuity/prediction.md#逐点的尺度比较)。令 $R_{xi}=1+|x-i|_\infty$。对 $0\le\theta<2\lambda-3$，在定标时间下有
$$
 \boxed{\qquad
       \int d\nu\int_{I_t\in sK}dt
        \int_{\substack{r>t\\ I_r\in sK}}
               R_{xi}^\theta\,\frac{P_r}{h_r}\,|d_r\log P_r|
                                   \lesssim_{\theta,K}1 .
      \qquad}                                                       \tag{2}
$$
第二个盒也可以换为任一固定倍的合格区域，使用相应区域的初始行和上界。

确实 $K_q(i,x)\le 2G(i,x)^2$，按[磁行二次误差](../frame/array.md#一次付出整张表的二阶范数)及 $s^\theta s^3g_s^2\to0$，上述区域中
$$
                \sup_x\sum_i R_{xi}^{\theta}G(i,x)^2\lesssim 1 .
$$
原核用 $3+\theta-2\lambda+2\epsilon<0$ 求和，差核平方乘 $s^\theta$，只付 $o(s^{3+\theta}g_s^2)$。$p_i\lesssim\sqrt{g_s}$，$\sum_{sK}G(W,x)\lesssim s^3\sqrt{g_s}$，$q_i=1$。变差积分与时间单位无关，第一枚时间另付 $1/(s^3b_s)$，代入 (1) 即得 (2)。


## 固定格距的全部对数变化

不要求原核的衰减，也不要求二荷比正底。对任意固定格距 $H$，
$$
     \int d\nu\int_{I_t\in sK}dt
       \int_{\substack{r>t\\ R_{xi}\le H}}
                       |d_r\log P_r|\lesssim_K H^3 .               \tag{3}
$$
事实上[双向半径导数](../traceaxis/slope.md#积分两侧的导数)逐图给出
$$
               |d_r\log P_r|\lesssim
                   \frac{dT_i}{q_r(i)}
$$
其中 $dT_i$ 表实际消耗的原始时间。故在每个 $i$ 的费用至多 $C\log(q_i/p(i))$，$p$ 为走完后的图。$sK$ 的固定宽邻域中 $q_i=1$。对固定 $t$ 求邻点和，再对 $t$ 积分。若弱桥没有访问 $i$ 则该项为零，若访问则在放开其余筛选的 $\nu$ 下，$T_i$ 条件于访问的律为 $\mathrm{Beta}(1,N/2)$，见[命中后的单点律](../traceaxis/slope.md#同一点的时间分布)，因此
$$
      \mathbb E_\nu\log(q_i/p(i))
            \lesssim \mathbb E_\nu T_i .
$$
交换邻点和时每个 $i$ 至多受 $C H^3$ 个 $x$ 影响，各处 $T_x\le1$。由扩大盒的总时间矩即得 (3)。

## 必要的高比值

取[末图响应消失 (3)](../fock/quench.md#与途中读数的反差)的 $D$、真实停法 $\sigma$，以及有限测度
$$
     d\Xi=\mathbf1_{\{\sigma<t<v,\ I_t\in sK,\ I_v\in D\}}
                          \,d\nu\,dt\,dv .
$$
在 (2) 的假设下，固定 $H,M$，旧点响应满足
$$
   \boxed{\quad
   \int_{\substack{r>t,\ R_{xi}>H\\
        i\notin sK\ {\rm 或}\ h_r>M R_{xi}^\theta P_r}}
                     (-d_r\log P_r)_+
                         \ \longrightarrow+\infty
                              \quad\text{依 }\Xi\text{ 测度}.
          \quad}                                                    \tag{4}
$$
因为总下降量至少是 $\log(P_t/V_p(I_t,f))$，由所引结果发散。删去部分在 $\nu\,dt$ 下由 (2)–(3) 紧，额外的 $v$ 时间先截断再用高矩即可。这里 $sK$ 仍可扩成任一固定倍的合格区域。$\lambda=15/8$ 时允许所有 $\theta<3/4$。

若初始图为全一，且 $W$ 对每个固定 $s$ 的支撑留在一座有限盒中，可在 (4) 去掉 $i\notin sK$ 这个选项。确实先限 $r$ 在出固定大盒以前。热力学极限下，(1) 右侧的 $i$ 和可在全格估计，原核的加权平方和一致有界，$G(i,f)\lesssim\sqrt{g_s}$ 在窗的固定倍盒外由[普通点态上界](../../continuity/prediction.md#逐点的尺度比较)同样成立。固定 $s$ 后再放大出盒半径，出盒质量趋零，由[过面反射](../twoplane/cut.md#总代价)逐个端点使用并按有限端窗加总，$t,v$ 也可以按高矩截断。对已扣旧路的表，没有把这一项丢掉。

(4) 没有排除在 $P_r$ 已经很小的情形，高比值沿多层距离反复出现。其作用是把固定近邻内的全部消耗与远处响应比温和的部分同时去掉。
