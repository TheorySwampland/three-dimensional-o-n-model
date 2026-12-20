# 用两个高斯中点控制跨两步代价

沿用[层边缘变分式](../center-kernel/action.md)的配平代价 $S$。以下不要求横层为球面乘积，也不对三份边缘假设一致的三角不等式。代价的核为
$$
       C(x,y)=\exp(-\beta|x-y|^2/2),\qquad x,y\in E\subset\mathbb R^d,
$$
其中 $E$ 紧，$\beta>0$。核乘上任意两侧相同的严格正连续单边因子不改变 $S$ 和最优耦合。记 $p,q,r$ 为 $E$ 上概率，$\Gamma_{pq}$ 为 $C$ 的熵正则最优耦合。给定 $(X,Y)\sim\Gamma_{pq}$，加一份独立标准高斯向量 $G$，记
$$
             B_{pq}=\operatorname{Law}(\sqrt\beta(X+Y)+G).
$$
这是[层间布朗桥](../center-kernel/heat.md#一连续切口)半步处的真实边缘乘 $2\sqrt\beta$，并且 $B_{pq}=B_{qp}$。

**更正。** 两个中点用共同的中层 $Y$ 和同一布朗噪声生成。以下 $\mathcal A$ 是两条路径的漂移差平方积分。只用中点终点律的 $W_2^2$ 代替 $\mathcal A$ 的早先论证有一个反向的不等式，本文撤回该替换，见末节。

**定理。** 取下文的同步观测，则
$$
 \boxed{\quad S(p,r)\le S(p,q)+S(q,r)+\tfrac38\mathcal A .\quad}       \tag{1}
$$
对[真实三层](../center-kernel/action.md#结论) $p=p_{j-1},q=p_j,r=p_{j+1}$，第二个变分不等式给
$$
                 V(p_j)-V(p_0)\le \tfrac38\mathcal A .                 \tag{2}
$$
这里 $p_0$ 为柱中心边缘，$j$ 是到中心的距离。

## 平分熵

记 $\varphi$ 为标准高斯概率，写
$$
          k(x,t)=\exp(\sqrt\beta\,x\cdot t-\beta|x|^2),\qquad
          \int k(x,t)k(y,t)\,d\varphi(t)=C(x,y).
$$
记 $\alpha_p$ 为自耦合的配平测度，即 $\Gamma_{pp}=C\,\alpha_p\otimes\alpha_p$。置
$$
       v_p(t)=\int k(x,t)\,d\alpha_p(x),\qquad
       A_p^t(dx)=k(x,t)\alpha_p(dx)/v_p(t).
$$
于是 $B_{pp}=v_p^2\varphi$。对 $(X,T)$ 的联合律，设 $T\sim\rho$，写
$$
  L_p(X,T)=\int D(\operatorname{Law}(X\mid T=t)\Vert A_p^t)\,d\rho(t)
                              +\tfrac12 D(\rho\Vert B_{pp}).
$$
这里 $D$ 为相对熵。若 $X\sim p$、$Y\sim q$ 且给定 $T$ 后二者独立，则
$$
                        S(p,q)\le L_p(X,T)+L_q(Y,T).                  \tag{3}
$$
事实上右边为 $(X,T,Y)$ 的联合律相对
$k(x,t)k(y,t)\alpha_p(dx)\alpha_q(dy)\varphi(dt)$
的广义相对熵 $\int\log(d\mu/d\nu)\,d\mu$。删去中点，再用[配平最小性 (6)](../center-kernel/action.md#一配平和单层代价)即得。若以 $\Gamma_{pq}$ 抽两端再按定义补高斯中点，(3) 取等号。两端相对于 $\alpha_p\otimes\alpha_q$ 的密度是 $C(x,y)$ 乘两侧的正函数之积，故加中点后确有条件独立性。此处也可直接在严格正连续核上按[配平构造](../periodic-threshold/balance.md)对两种不同边缘交替归一化。

展开以后，若 $T\sim\rho$，记 $\lambda_t$ 为给定 $t$ 后 $X$ 的条件律，则
$$
 L_p(X,T)
    =\int \log\frac{d\lambda_t}{k(\cdot,t)d\alpha_p}(x)
                       \,d\lambda_t(x)d\rho(t)
            +\tfrac12 D(\rho\Vert\varphi).                            \tag{4}
$$
第一项中的归一化因子 $v_p$ 正好消去。

## 给定共同中层的同步观测

抽 $Y\sim q$。分别考虑 $(X,Y)\sim\Gamma_{pq}$ 与 $(Z,Y)\sim\Gamma_{rq}$。用 $a=-,+$ 标记两个核，令 $\nu^y_-,\nu^y_+$ 分别为 $X,Z$ 给定 $Y=y$ 的条件律。对每个 $a$，目标轨道分布是先抽 $\xi\sim\nu_a^y$，再加独立布朗噪声，读出
$$
             \sqrt\beta\,t(y+\xi)+\widetilde W_t,\qquad 0\le t\le1 .
$$
时刻 $t$ 的漂移预测 $b_a(t,z,y)$ 为给定观测后的 $\sqrt\beta (y+\xi)$ 均值。后验是将 $\nu_a^y$ 乘上
$$
      \exp\big(\sqrt\beta\, z\cdot(y+\xi)-t\beta|y+\xi|^2/2\big)
$$
再归一。因而只读当时位置 $z$，漂移有界，且关于 $z$ 一致 Lipschitz，导数是有界信号的后验协方差。

以独立于 $Y$ 的**同一**标准布朗运动 $W$ 生成
$$
  dT_t^a=dW_t+b_a(t,T_t^a,Y)\,dt,\qquad T_0^a=0 .
$$
因原观测减去预测积分是协变差为 $tI$ 的连续鞅，每侧都具有所需轨道分布。给定 $Y$，每条轨道都能恢复 $W$。所以 $b_t^a=b_a(t,T_t^a,Y)$ 同时是公共滤过下的鞅。置
$$
 T=T_1^-,\quad U=T_1^+,\quad M=(T+U)/2,\qquad
 \mathcal A=\int_0^1\mathbb E|b_t^- - b_t^+|^2\,dt .
$$
$T,U$ 分别服从 $\rho=B_{pq},\sigma=B_{rq}$。在抽完两份轨道后，再各按其终点后验条件独立抽 $X,Z$。这些后验各自只依赖 $T$ 或 $U$，因为按 (3) 等号的三元组结构，原来的 $X,Y$ 给定 $T$ 独立，$Z,Y$ 给定 $U$ 独立。于是
$$
 \boxed{\qquad
   \sqrt\beta\,\mathbb E[(T-U)\cdot(X-Z)]
     =\mathbb E\left[\left(\int_0^1(b_t^--b_t^+)\,dt\right)
                             \cdot(b_1^--b_1^+)\right]=\mathcal A .
 \qquad}                                                              \tag{5}
$$
末步用公共滤过鞅性质。这里直接估计伸缩项，无需两份终点之间的最优输运映射。

## 条件熵还原成无条件熵

用 $D_c(H)=\mathbb E D(\operatorname{Law}(H\mid Y)\Vert\varphi)$。有
$$
 D_c(M)\le\tfrac12[D_c(T)+D_c(U)]-\tfrac18\mathcal A .
$$
确实 $D_c(T_1^a)=\tfrac12\mathbb E\int_0^1 |b_t^a|^2dt$，因为对上面的后验归一因子取对数并沿轨道用 Itô 公式，漂移为 $|b_t^a|^2/2$，且终点归一因子正是相对于标准高斯的密度。对 $M$ 使用平均漂移平方积分的一半作上界。取任意光滑有界且导数有界的测试 $g$，对标准高斯热半群写 $u(t,z)=\log P_{1-t}e^g(z)$，则
$\partial_tu+\Delta u/2=-|\nabla u|^2/2$。给定 $Y$，沿平均轨道的期望增量至多为平均漂移平方积分的一半。以 $g$ 取熵的变分上确界即得。此处没有要求平均漂移可由平均轨道恢复。

写 $A_q^z$ 对 $q$ 的对数密度为
$$
        h(y,z)=\log k(y,z)+\log(d\alpha_q/dq)(y)-\log v_q(z).
$$
它对 $z$ 凹。对 $H=T,U,M$ 记
$$
 d_H=\mathbb E D(\operatorname{Law}(Y\mid H)\Vert A_q^H).
$$
熵链式法则给
$$
       D(\operatorname{Law}(H)\Vert\varphi)=D_c(H)-\mathbb E h(Y,H)-d_H .
$$
对 $M$ 丢去 $-d_M$，由凹性
$$
 D(\operatorname{Law}(M)\Vert\varphi)\le
 \tfrac12[D(\rho\Vert\varphi)+D(\sigma\Vert\varphi)+d_T+d_U]
                                                  -\tfrac18\mathcal A . \tag{6}
$$

## 省去中间一层

保留 $(X,M)$ 和 $(Z,M)$ 的联合律，重新按 $M$ 条件独立拼接。由 (3) 得 $S(p,r)\le L_p(X,M)+L_r(Z,M)$。在 (4) 中把 $T$ 换成 $M$ 时，$X$ 的条件熵项相对其先验只会减小，因为 $X$ 给定 $T$ 后与 $M$ 条件独立。另一端同样处理。两端的 $-\log k$ 总变化是
$\sqrt\beta\,\mathbb E[(T-U)\cdot(X-Z)]/2$。由 (5)、(6)，
$$
 S(p,r)\le L_p(X,T)+L_r(Z,U)+\tfrac12(d_T+d_U)+\tfrac38\mathcal A .
$$
在右端加减 $L_q(Y,T)+L_q(Y,U)$，用原两次 (3) 的等号，得到
$$
 \boxed{\quad
 S(p,r)+\tfrac12\big[D(\rho\Vert B_{qq})+D(\sigma\Vert B_{qq})+d_T+d_U\big]
       \le S(p,q)+S(q,r)+\tfrac38\mathcal A .
 \quad}                                                               \tag{7}
$$
这证明 (1)。

若容许将 (1) 的 $3/8$ 换为 $1/2$，有更短的证明。给定同一组 $X,T,U,Z$，以独立公平硬币选 $T,U$ 之一为新中点 $M'$，在 (3) 中仍按这个中点条件独立拼接。中点的相对熵由凸性至多为两端平均，两个条件熵项仍按数据处理。两份 $-\log k$ 的变化平均仍恰为 (5) 的一半。丢弃原来的两项 $L_q$ 即得此版本，无需 (6)。

## 柱上的一个充分条件

给定共同自旋层 $Y$ 后，自耦合中点的核为
$$
            B_q^Y(dt)= k(Y,t)v_q(t)\varphi(dt)/(C\alpha_q)(Y).
$$
它是 $\sqrt\beta(Y+Y')+G$ 的律，其中 $Y'$ 取自耦合的另一层条件律。因此
$$
  D(\operatorname{Law}(Y,T)\Vert q(dy)B_q^y(dt))
   = D(\rho\Vert B_{qq})+d_T\le 2L_q(Y,T),
$$
另一侧类似。按[沿途协方差](susceptibility.md)可将这些条件熵转换为 $\mathcal A$ 的一个带放大倍数的上界。若每个充分大的 $L$ 都有
$$
              \sum_{2\le j<L/2:\ \mathcal A\le C(s_j+s_{j+1})}
                                   \frac1j\ge c\log L
$$
且 $C,c>0$ 与 $L$ 无关，则由[跨两步比较的累积](../center-kernel/action.md#三跨两步比较的累积)与[端部上界](../ising-ii/center.md)，普通居中自由柱的局部聚点沿柱方向平移不变。这里尚未证明这些指标的存在。

## 只比较终点时的方向

若用 $W_2$ 的最优耦合 $(T',U')$，相对标准高斯的对数密度记为 $l_\rho,l_\sigma$，高斯相对熵的位移凸性给
$$
  \mathbb E[(T'-U')\cdot(\nabla l_\rho(T')-\nabla l_\sigma(U'))]
                          \ \ge\ W_2^2(\rho,\sigma).
$$
两端一阶切线界相加给此方向，不能用右侧上界左侧。比如一维中心高斯标准差分别为 $a,b>0$ 时，左边是 $(a-b)^2(1+1/(ab))$。因此 (5) 特意使用同步观测的漂移差。虽然 $W_2^2(\rho,\sigma)\le\mathcal A$，其反向比较没有从这些式子得到。
