# 带一枚有号反端的三腿读数传到远面

**研究推导，待复核。** 三维最近邻零场铁磁单位球面，固定有限 $N\ge2$，取[周期磁化率端点](../../continuity/endpoint.md#定理) $\beta_*$ 的平移不变态，先取热力学极限。写 $z=s^1+\mathrm i s^2$，$V(a,b)=\langle z_a\bar z_b\rangle$。只用平面稳定性、$G(x)=V(0,x)\lesssim(1+|x|)^{-1}$ 及[反射衰减](../../continuity/prediction.md#结论)。

$p$ 是非负格点概率，$\delta$ 是实格点窗，二者支在 $Q_u$，$u\ge1$。假设
$$
                \sum_i|\delta_i|\le C_0 u,\qquad V(p,|\delta|)\le C_0.
$$
例如 $\delta$ 可为两个尺度不超过 $u$ 的球壳之差，$p$ 可以是内区的任意单点。令
$$
 \begin{aligned}
         q_p(\delta)^2
               &=2V(p,\delta)^2
                             -\tfrac12\langle z_p^2\bar z_\delta^2\rangle,
            & U&=z_p^2\bar z_\delta .
 \end{aligned}
$$
按[固定正源的半范数](trace.md#只用非负的固定正荷源)，$q_p(\delta)\ge |V(p,\delta)|$。

## 结论

在距原点 $D\ge16u$ 的任一坐标整面，$\Theta$ 为镜射加共轭，则
$$
       \boxed{\quad
            D\langle U\,\Theta U\rangle
                 \le C\big(q_p(\delta)^2+u/D\big).
                   \quad}                                           \tag{1}
$$
更一般地，远处读数 $z_w$ 的位置距原点至少 $D$ 时，只需将整面取在最大坐标中间，可得
$$
        |\langle U\bar z_w\rangle|
             \le \frac{C}{D}\sqrt{q_p(\delta)^2+u/D} ,
$$
这里 $w$ 是单点，$D\ge 64u$。直接用高次磁矩的无号上界会丢掉 (1) 的两项小量。下面在两个实参数上同时放大有号窗，仅用普通二次系数的界恢复四次系数。

## 一个中性读数

令 $H=z_p\bar z_\delta$。在六个距原点 $2u$ 的整面上，$H$ 的反射平方范数至多常数，$u$ 可向上取整。确实对两份 $\delta$ 取绝对值，平面四腿只可能同侧各接一对，或跨面接 $p,p^\theta$ 及 $|\delta|,|\delta|^\theta$。前一种费用至多 $C_0^2$，后一种至多 $C u^{-1}\cdot u$，见[四标号三角](../../large-charge/labelexchange.md#三角不等式)。对 $H-V(p,\delta)$ 用[远面衰减 (1)](../../continuity/prediction.md#结论)，得
$$
              |\langle H\,\Theta H\rangle|
                           \lesssim q_p(\delta)^2+u/D .               \tag{2}
$$
可分别用于实部、虚部。此处中性项的均值保留的是准确的带号二点。

## 两个实参数

记位置镜射为 $\theta$，置
$$
     P=\sqrt D\,p,\qquad Q=P^\theta,\qquad
     A=\delta/\sqrt D,\qquad B=A^\theta,\qquad
         \epsilon=u/D,\qquad h=\sqrt{q_p(\delta)^2+\epsilon}.
$$
考察整函数
$$
    Z(x,y;s,t)=
       \left\langle\exp\left[-\mathrm i
             (x z_P+y\bar z_Q+s z_B+t\bar z_A)\right]\right\rangle .
$$
对实 $s,t$，由[实稳定逼近](../../continuity/cone-source.md#两个独立荷源及定向作用)，关于 $x,y$ 联合实稳定或恒零。确实 $A,B$ 给原始实稳定变量的实边界平移，$P,Q$ 的方向非负。实系数也由荷配平可见。在热力学极限上可先取有限窗，再局部一致取限。

记 $C_{abmn}=[x^a y^b s^m t^n]Z$。除非 $a+m=b+n$ 否则为零。用正展开及[同号逐根比较](../plateau/planar.md#每条腿的对数费用)，有
$$
                        |C_{abmn}|\le C\epsilon^{m+n-a-b}.            \tag{3}
$$
事实上以 $\epsilon(P+Q)$ 的两种方向及 $\epsilon^{-1}(|A|+|B|)$ 的相应两种方向放大，所有项绝对值之和至多
$$
    \exp V\big(\epsilon P+\epsilon^{-1}|B|,
                              \epsilon Q+\epsilon^{-1}|A|\big)\le C .
$$
这里 $V(P,Q)\lesssim1$，$V(P,|A|)=V(|B|,Q)\le C_0$，而 $V(|B|,|A|)\lesssim\epsilon^2$。指数上界也可固定反号方向，沿正号方向积分原点的同号对数导数上界。

取 $|s|,|t|\le c/h$，$c$ 固定充分小。在此实正方形上，$|Z(0,0;s,t)-1|\le 1/2$，因 (3) 的非常数项有 $m=n\ge1$ 及 $h\ge\sqrt\epsilon$。并且
$$
           |[x^a y^b]Z(x,y;s,t)|\lesssim1
                              \qquad (a+b\le2).
                                                                    \tag{4}
$$
逐项核对如下。

* $a+b=1$ 时，$m+n=1$ 的项用 $|V(P,A)|=|V(B,Q)|\le h$。$m+n\ge3$ 的项用 (3) 即可。
* $a+b=2$ 时，$m+n=0$ 的项只用 $V(P,Q)$。当 $m+n=2$，若 $a=2$ 或 $b=2$，则由半范数定义
  $$
       |\langle z_P^2\bar z_A^2\rangle|
                       \le 4 V(p,\delta)^2+2q_p(\delta)^2\le 6h^2 ,
  $$
  另一个情形作反射。若 $a=b=1$，系数是
  $\langle z_P\bar z_A z_B\bar z_Q\rangle=\langle H\,\Theta H\rangle$，用 (2) 正好也是 $O(h^2)$。
* 剩余 $m+n\ge4$ 时，(3) 放大后至多 $C c^{m+n}\epsilon^{(m+n)/2-2}$，可求和。

## 实根及低次截断

在实正方形的每一点，沿 $(x,y)=v(1,b)$，$b=1,\ldots,5$，关于 $v$ 取实根多项式逼近。常数项有正下界，一、二阶系数由 (4) 一致有界，故四阶系数一致有界。确实除常数项后根倒数的和及平方和有界，三次与四次幂和也有界，代入初等对称式即可。以 $b$ 插值得
$$
                      |[x^2 y^2]Z(x,y;s,t)|\le C .
$$
把 $s,t$ 分别写成 $c S/h,c T/h$，$|S|,|T|\le1$。这里 $m=n$，$m\ge4$ 的项按 (3) 至多 $C c^{2m}\epsilon^{m-4}$，故去掉这些项仍在实方形一致有界。剩下的次数固定，再插值取 $ST$ 项，得到
$$
              |C_{2211}|\lesssim h^2 .
$$
按各腿的 $D$ 次幂与阶乘，$C_{2211}=-D\langle U\,\Theta U\rangle/4$，即得 (1)。
