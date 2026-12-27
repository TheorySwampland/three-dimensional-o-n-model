# 单键热响应在全格上的绝对和极限

研究推导，待复核。三维最近邻单位球面，有限 $N\ge2$，有序紧区间 $J$，$h=R^{-2}$，$\beta\in J$。取横轴 $Y$、纵轴 $T$。对 $e=(z,z+\mathbf e_v)$ 写
$$
  E_e=s_z\cdot s_{z+\mathbf e_v},\quad
  b_e(y)=\frac{\operatorname{Cov}_h(E_e,Y_0Y_y)}{K(y)},\quad
  c_{e,h}(x)=\frac{\operatorname{Cov}_h(E_e,T_x)}M,\quad
  c_{e,0}(x)=\frac{\operatorname{Cov}_{\nu_T}(E_e,T_x)}m ,
$$
其中 $K(y)=\mu_h(Y_0Y_y)$，$\nu_T$ 为沿 $T$ 选向的零场纯态。$a=y/R$ 取在不含原点的固定紧集，允许任意方向。用[单键三点](elbow.md)的 $W(u)=\exp(-\sqrt{m/\rho}|u|)/(4\pi |u|)$ 及[方向响应](directional.md)的 $d_{v\alpha}$，置
$$
  P_v(u,a)=-\frac{
    \tfrac13(\partial_\beta m) W(u)W(u-a)
     +\sum_\alpha d_{v\alpha}\partial_\alpha W(u)\partial_\alpha W(u-a)}
                    {\rho W(a)} .
$$
在 $u=0,a$ 处规定为零。两个奇点都是局部可积的。

## 结论

任意 $\epsilon>0$，有
$$
 \boxed{\qquad
     \sum_e\left|b_e(y)-c_{e,0}(0)-c_{e,0}(y)-R^{-3}P_v(z/R,a)\right|
                             \le C_\epsilon R^{-1+\epsilon}.
       \qquad}                                                      \tag{1}
$$
边和取每条实际近邻键一次。因此能在三项的分解中再乘任意逐边变化的有界系数，也能单独对剩余部分取正部。特别地，若 $S$ 任意，$\# S=o(R^3)$，且包含到两个端点距离 $\le L_R$ 的全部键，$L_R\to\infty$，则
$$
   \sum_{e\notin S} (b_e(y))_\pm
          =\sum_v\int_{\mathbb R^3}(P_v(u,a))_\pm\,du+o(1).
                                                                    \tag{2}
$$
这里 $x_+=\max(x,0),\ x_-=\max(-x,0)$。这把[原先的删边结论](interior.md#结论)扩大到体积的任意无穷小比例，且允许在相加前区分正负。

## 两端的绝对估计

先有
$$
 \begin{aligned}
       |c_{e,h}(x)|+|c_{e,0}(x)|
                        &\lesssim_\epsilon (1+|x-z|)^{-4+\epsilon},\\
       \sum_e |c_{e,h}(x)-c_{e,0}(x)|
                        &\lesssim_\epsilon R^{-1+\epsilon}.
 \end{aligned}                                                       \tag{3}
$$
由[全频率单腿 (5)、(6)](symbol.md#沿固定频率变场)，$A(k)/h$ 在 $h\downarrow0$ 有一致极限，误差 $O_\epsilon(R^{-1+\epsilon})$，且极限与 $e_0$ 的差为 $O_\epsilon(|k|^{1-\epsilon})$。按局部收敛，逆变换就是零场相应协方差。除以 $M$ 或 $m$ 不影响这些精度。

按[高阶反射平均](../thermal/mixed.md#从谱回到局部交矩)，在 $r=1+|x-z|$ 大时取宽 $s=\lfloor r^{1-\theta}\rfloor$ 的带号平滑，任意小固定 $\theta>0$。零场谱扣常数后，积分至多 $C_\epsilon s^{-4+\epsilon}$，因此得零场第一行。在 $r\le R$ 的正场，扣常数后的谱多出 $C_\epsilon R^{-1+\epsilon}$，平滑后至多多出 $C_\epsilon R^{-1+\epsilon}s^{-3}$。$r>R$ 时可将正场误差界放宽为 $C_{\epsilon,\eta}R^{-1+\epsilon}(1+r/R)^{-\eta}$ 乘平滑体积倒数，方法是把正场的粗远尾与已有界插值。具体地，对未扣常数的正场，已有 $C_\epsilon r^{-3+3\theta}R^{-1+\epsilon}$ 加任意负幂 $r^{-A}$；另有[正场位移尾](../thermal/cascade.md#体量与有限图)的 $C\exp(-c\log^2(2+r/R))$。以任意小正权取后者，吸收任意固定尾幂，只需预先缩小容许损失。故第一行成立。比较两场时若 $r\le R$，改取 $s=\lfloor r R^{-\theta}\rfloor$，不到二时直接用 Fourier 一致界。去平滑的误差任给 $R^{-A}$，故对 $r\le R$ 求和至多损失 $R^{3\theta}$ 和一份对数。外尾用第一行。这证明 (3)。

## 双变量反演

将单键固定在原点，记两磁腿的位置为 $x,w$，$\mathcal K(x,w)=\operatorname{Cov}_h(E_v,Y_xY_w)$。在[全频率展开 (1)](symbol.md#两条磁腿的全频率展开)除以 $h^2$ 反演。前两项分别恰为 $c_{(0,\mathbf e_v),h}(x)K(w)$ 与交换项。第三项使用
$$
   L(x)=\mathcal F^{-1}\{\chi(k)t_*(k)/h\}(x),\qquad
   L_\alpha(x)=\mathcal F^{-1}\{-\mathrm i k_\alpha \chi(k)t_*(k)/h\}(x).
$$
因此前三项合计为
$$
 \mathcal K_0(x,w)=
       c_{(0,\mathbf e_v),h}(x)K(w)+c_{(0,\mathbf e_v),h}(w)K(x)
         -h e_0 L(x)L(w)-\sum_\alpha d_{v\alpha}L_\alpha(x)L_\alpha(w).
                                                                    \tag{4}
$$
记 $r_x=1+|x|$。在 $x\ne0$ 有
$$
       L(x)=\lambda R^{-1}W(x/R)+O_A(r_x^{-A}),\quad
       L_\alpha(x)=\lambda R^{-2}\partial_\alpha W(x/R)+O_A(r_x^{-A})
                        \qquad(\lambda=m/\rho)
                                                                    \tag{5}
$$
对任意 $A$ 成立。去掉截断的连续高频尾在固定离零的频率以外逐环带分部积分即可。零点的两个格核都有一致上界。在 $r_x$ 大处，固定 $j$ 阶同向差分分别至多 $C_j r_x^{-1-j}$、$C_j r_x^{-2-j}$，由连续核同样得到。

令 $x=-z,\ w=y-z$，$d=\min(r_x,r_w,R)$。先限 $|z|\le R^{1+\eta}$，$\eta>0$ 任意小。则
$$
        |\mathcal K(x,w)-\mathcal K_0(x,w)|
                     \lesssim_\epsilon R^{-2+\epsilon} d^{-3}.        \tag{6}
$$
只须在两处位置分别取宽 $s_1=\lfloor R^{1-\theta}\rfloor$ 和 $s_2=\lfloor d R^{-\theta}\rfloor$ 的平均，后者不足二用恒等。$d$ 至少为小固定倍 $R$ 时，用[三处差分](elbow.md#从波到点)，三处中两处有间隙，另一处由共同反移即可。$d$ 更小时对远端磁腿用大宽度，对近端磁腿用小宽度。远端与另两处在一轴上相隔 $cR$。近端与原点若不能同时与其余两处沿一轴相隔 $c d$，则原点必可做到，用共同反移即可。故实际三点在这两个宽度上分别有足够高阶的差分。平均可先处理近端，再处理远端。对 (4) 的两点因子，同样的差分来自两处转移和 (5)。选充分高固定阶，去平均误差可为 $O(R^{-A})$。对平均后的差直接用全频率余项，至多
$$
        C_\epsilon R^{1+\epsilon}s_1^{-3}\max(1,s_2)^{-3}.
$$
预先缩小损失和 $\theta$ 即得 (6)。这里不能只用两频率都靠近原点的展开。

## 换回两处局部响应

对 (6) 除以 $K(y)\asymp R^{-1}$ 后求和，界为 $O_\epsilon(R^{-1+\epsilon})$，因为端点各只付对数，外段多付 $R^{3\eta}$，可预先缩小参数。$|z|>R^{1+\eta}$ 的实际三点、实际正场两点乘积及截断核均有任意负幂的绝对尾，分别由正场位移尾及 (5)。在 (4) 后两项中换入 (5)，再除以 $K(y)$，切口误差的绝对和至多 $C R^{-1}$，因为一枚腿距原点至少 $cR$，梯度核在此为 $O(R^{-2})$，另一枚误差可和。恰在端点处用 (4) 的有界格核也只付 $O(R^{-1})$。用[横向位置核](../thermal/endpoint.md#频率与空间)把分母换成 $R^{-1} A W(a)$，$A=m^2/\rho$，其相对误差 $O_\epsilon(R^{-1+\epsilon})$ 乘上的是一致可和的格上主项。用 $\lambda^2/A=1/\rho$ 得到 (1) 中的 $P_v$。

还有第一项中 $K(y-z)/K(y)$ 的替换。$|z|\le cR$ 时该比值与一之差至多 $C_\epsilon (|z|/R+R^{-1+\epsilon})$，由同一位置核及连续核的导数界。乘 $c_{e,h}(0)$ 后用 (3) 第一行求和。$|z|>cR$ 时用 $K(y-z)\lesssim (1+|y-z|)^{-1}$ 和 (3)，在 $|y-z|\le c' R$ 另按该距离求和，代价仍为 $O_\epsilon(R^{-1+\epsilon})$。第二项相同。最后用 (3) 第二行撤场，得 (1)。

对 (2)，两端局部项在保留处的绝对和由 (3) 趋零。$P_v$ 在两端至多是距离的负二次幂，远端有指数尾。故格和在半径 $\delta R$ 的接触邻域至多 $C\delta$，其余部分删去 $o(R^3)$ 条边只改动 $o_\delta(1)$。逐次取极限就得到相应积分。
