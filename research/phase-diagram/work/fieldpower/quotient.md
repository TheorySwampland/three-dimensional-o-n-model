# 只用普通次数表的大方差方向

研究推导，待复核。在[迟时条件](late.md)中保留同样的附加假设
$$
      \mathbb E_\lambda
                \big[\mathbf1_H\bar W_i\log_+(\bar W_i/M)\big]
                            =o(u^{11}\log(1/u)).
$$
体积如[三维短绕路](detour.md#周期可选为多项式)取多项式大小。以下没有混合参数，协方差阵在**未加被动外腿**的普通图上算，场仍为 $fX+fZ$。$t$ 表示全部自环强度。记 $C^0(n,t)$ 为给定总表 $n$ 后普通半度数的协方差阵，
$$
      W=W_i(t,n),\qquad v_j=1-\frac{W_i(t,n-e_j)}W,\qquad
        E_v=\sum_j n_j v_j^2 ,
$$
在 $n_j=0$ 处置 $v_j=0$。取固定 $C_0>2$，置 $\mathcal N=\{\max_j n_j\le C_0t\}$。对 $\sigma>t_0$ 定义
$$
    [F]_\sigma=\int_\sigma^\infty
          \mathbb E_t[\mathbf1_H W\mathbf1_{\mathcal N} F]\,
                                                       \frac{dt}t.
$$

## 结论

存在 $\sigma\in[u^{-2+1/20},u^{-2+1/40}]$，使
$$
 \boxed{\quad
       [E_v]_\sigma\asymp u^{11}\log(1/u),\qquad
       [v^\mathsf T C^0 v]_\sigma
                       \ge(1/2-o(1))[E_v]_\sigma .
         \quad}                                                       \tag{1}
$$
特别地，给定任何可看整份表选择的点集 $A$，若 $|A|\le\delta t$，在 $v$ 中清零 $A$ 后的向量记为 $v'$，则
$$
    \boxed{\quad
     [ (v')^\mathsf T C^0 v']_\sigma^{1/2}
        \ge \big[1/\sqrt{2}-o(1)-C\sqrt\delta\big]\,
                                             [E_v]_\sigma^{1/2}.
          \quad}                                                      \tag{2}
$$
例如可删掉每个时刻以 $i$ 为中心、半径 $o(t^{1/3})$ 的球。这是积分意义下对**空间支撑**的限制，未保证每张表上单独成立。

## 熵的二阶时间式

先固定 $a$。取[计数生成元](clock.md#两个方向的速率)中 $p_t=\mu_t^a$ 的情形，此处正向速率为固定 $b_j=1-a_j$，负向速率为 $l_j=B_t(n-e_j)/B_t(n)$，二次下降系数为 $l_{jk}$。令
$$
   D_a(t)=\mu_t^a[W\log(W/\bar W_i)],\qquad
   I_a(t)=\mu_t^a\sum_j b_j\Psi(W,W_{+j}),
       \quad\Psi(x,y)=x\log(x/y)-x+y .
$$
则 $-D_a'=I_a$，并有
$$
     \boxed{\qquad
       -I_a'\ge \frac1t\mu_t^a\!\left[W\sum_j l_j v_j^2\right]
                   -\frac1{t^2}\mu_t^a[W v^\mathsf T C^0 v].
                \qquad}                                              \tag{3}
$$
确实 $\partial_t W=\sum_k l_k(W_{-k}-W)$，所以 $(W,W_{+j})$ 的时间导数是对两者同时用上述逆向算子，再在第二项添
$$
                   -\sum_k[(l_k)_{+j}-l_k]\,(W-W_{-k})_{+j}.
$$
当 $n_k=0$ 时，凡乘 $l_k$ 的项均按零处理。$\Psi$ 联合凸，故逆向算子的部分与 $\partial_t\mu_t^a$ 一起给 $I_a'$ 非正的贡献。对附加项用 $\partial_y\Psi=1-x/y$，然后在 $j$ 处移位，得
$$
     -I_a'\ge
       \mu_t^a\!\left[W\sum_{jk}(l_j l_k-l_{jk}) v_j v_k\right],
$$
再用[自环二阶式 (1)](clock.md#两个方向的速率)即得 (3)。有限图上 $W\ge f>0$，时间紧区间中比值和所需导数只有次数的多项式增长，允许逐项微分。

## 二次近似的误差

记 $D(t),I(t)$ 为上式分别乘 $\mathbf1_H$ 后按 $\lambda(da)$ 的积分。置
$$
       L=\log(1/u),\qquad T=u^{-2+1/20},\qquad T'=u^{-2+1/40}.
$$
按[迟时熵界 (3)](late.md#用相对熵支付全部混合)，有 $D(T')\gtrsim u^{11}L$，$D(t_0)\lesssim u^{11}L$。故按对数平均在 $[T,T']$ 内选 $\sigma$，使 $\sigma I(\sigma)\lesssim u^{11}$。因 $D(\infty)=0$，有
$$
              \int_\sigma^\infty I(t)\,dt\asymp u^{11} L .
$$
移位给出
$$
         I_a(t)=\mu_t^a\left[ W\sum_j l_j
                     \big((1-v_j)\log(1-v_j)+v_j\big)\right] .
$$
在 $\mathcal N$ 内且 $n_j>0$，按[普通部分 (2)](detour.md#给定总次数后的普通部分)，
$t l_j=n_j(1+O(1/t))$。若 $|v_j|\le t^{-1/1000}$，括号为 $v_j^2(1+O(t^{-1/1000}))/2$。其余项及 $v_j^2$ 都以 $C(2-v_j)^2$ 为上界，按[短绕路 (1)](detour.md#结论)在 $[T,\infty)$ 上的总误差为 $o(u^{11})$。$\mathcal N$ 外的任意固定次数多项式、$t$ 或 $1/f$ 的固定幂，在所用改权下的时间积分为任意高阶小量，见同页[自环占比](detour.md#被动标记和自环占比)。因此
$$
    \int_\sigma^\infty I(t)\,dt
       =(1/2+o(1))[E_v]_\sigma+o(u^{11}).
$$
这证明了 (1) 的第一项。

在 (3) 乘 $t$，对 $\lambda$ 及 $[\sigma,r]$ 积分，用
$\int_\sigma^r -t I'(t)dt=\sigma I(\sigma)-rI(r)+\int_\sigma^r I(t)dt$。由于 $rI(r)\ge0$，送 $r$ 至无穷，上式的二次近似给
$$
     [v^\mathsf TC^0 v]_\sigma
          \ge(1-o(1))[E_v]_\sigma
                     -\sigma I(\sigma)-\int_\sigma^\infty I(t)\,dt
                     -o(u^{11}).
$$
这就得到 (1)。此处 $C^0$ 在 $\mathcal N$ 外至多用 $\operatorname{Tr} C^0\le\sum n_i^2$，故删去该部分的误差仍可忽略。

最后，在 $\mathcal N$ 上有 $C^0_{jj}\le C n_j/t$。给定当前表后用半正定性，
$$
      (v-v')^\mathsf T C^0(v-v')
       \le \frac Ct\left(\sum_{j\in A}\sqrt{n_j}\,|v_j|\right)^2
                                  \le C\delta E_v .
$$
用三角不等式即得 (2)。尚缺对删去这些点后的方向使用[方向尾界](direction.md)的估计。大方向的权本身是被动标记的离散对数变化，取决于所见的全部次数。
