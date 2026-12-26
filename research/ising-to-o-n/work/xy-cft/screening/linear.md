# 用一枚无穷小场比较任意弱根的内点响应

**原格推导，待复核。** 三维最近邻铁磁 XY 取自由态的磁化率端点 $\beta_\chi$。这里把[单根命中](../twoleg/jump.md#局部要求与结论)用两次。第一次在内点本身加场，只在距内点一段距离的环带上使用命中比较。这样可先给内点响应的上界，再将单根估计中的最大磁化换成另一枚弱根的体窗响应。特别，[所有尺度至多损任意小幂](../column/height.md)对下述两项结论也成立。

## 一般倍率

记 $X_r=\sum_{i\in Q_r}G_\infty(0,i)$，$u_r=X_r/r^3$，$Q_r$ 用最大范数，$F_{r,z}=\operatorname{unif} Q_r(z)$，$F=F_{3s,0}$。取有限自由原格图，在 $Q_{10s}$ 内完整，外部允许任意删弱格边和振幅，$x,y$ 在 $Q_{10s}$ 外。用 $G$ 表这张图零场时的复点积，$\mu_{xy}$ 为总质量 $G(x,y)$ 的零场普通桥。固定整数 $L\ge10$，用 $A_L(t)\ge1$ 表[单根比较 (1)](../column/height.md)中以 $u_t$ 作分母、去掉 $t^\epsilon$ 后的最小常数。具体地，在 $Q_{Lt}(z)$ 内完整，$v$ 与非负纵场 $h$ 的支撑在外，若
$$
             0<f\le \sqrt{u_t},\qquad
                       \max_{Q_{3t}(z)} m_h\le f ,
$$
则真实横路满足
$$
      \mu_{vh,h}\{\gamma\cap Q_t(z)\ne\varnothing\}
                    \le A_L(t)\,f\,G(v,F_{3t,z})/u_t.
$$
定义
$$
        D(s,t)=\frac{t}{s}\frac{X_s}{X_t}A_L(t),
        \qquad 1\le t\le s/(100L).
$$
则有
$$
 \boxed{\begin{aligned}
          \max_{i\in Q_{2s}}G(y,i)&\le C D(s,t)G(y,F),\\
      \mu_{xy}\{\gamma\cap Q_s\ne\varnothing\}
              &\le C D(s,t)D(s,r)\frac{G(x,F)G(y,F)}{u_s},
                            \qquad 1\le r\le s/(100L).
 \end{aligned}}                                                       \tag{1}
$$
不要求 $s,t,r$ 或中间尺度是增长纪录。也可分别对 $t,r$ 取下确界。

## 在内部点加场

先取外根 $v$ 与场点 $i$ 都在 $Q_{Lt}(z)$ 外。对 $h=\lambda\delta_i$，$\lambda>0$，由横向响应与 Ward 有
$$
        m_h(j)\le\lambda G(i,j)/2,\qquad
                    \mu_{vh,h}=\lambda\mu_{vi,h}.
$$
其中 $\mu_{vi,h}$ 仍用单个横分量。固定当前有限图，取 $f=\lambda\max_{Q_{3t}(z)}G(i,\cdot)/2$，$\lambda$ 充分小时满足上界。若最大值为零，可取 $f$ 后送零。除以 $\lambda$ 再令 $\lambda\downarrow0$，得到
$$
   \mu_{vi}\{\gamma\cap Q_t(z)\ne\varnothing\}
       \le \frac{A_L(t)}{u_t}\,G(v,F_{3t,z})
                                  \max_{j\in Q_{3t}(z)}G(i,j).     \tag{2}
$$
确实由[逐路增场配分比](../arm/vacuum.md#记号与抽路)，指定横路的质量在撤场时逐项趋于零场单分量桥质量，且由它上盖。零场复单位桥恰多因子二，抵消所取 $f$ 中的二。这里不需对任何非零强度下的条件路径律作连续性假设。

现在固定 $i\in Q_{2s}$。在 $t\mathbb Z^3$ 上取中心 $z$ 使 $s/4\le|z-i|_\infty\le 3s/4$。每条从 $y$ 到 $i$ 的路至少进入 $c s/t$ 座这样的 $Q_t(z)$。只须在距 $i$ 介于 $s/3$ 与 $2s/3$ 的层中每隔 $4t$ 取一个首次到达点及其最近网格中心。各座 $Q_{Lt}(z)$ 都完整，且 $i,y$ 都在外。各窗 $Q_{3t}(z)$ 包含于 $Q_{3s}$，重叠有界，并且
$$
            \max_{j\in Q_{3t}(z)}G(i,j)\le C u_s .
$$
这是由 Ginibre 补满全格后用[轴值位置比较](../../infrared/scale.md#自由态与两个方向的反射)，只用距 $i$ 为固定倍数 $s$ 的上界。对 (2) 取 $v=y$ 后求和得
$$
  (s/t)G(y,i)
      \lesssim A_L(t)(u_s/u_t)(s/t)^3G(y,F).
$$
因 $(s/t)^2u_s/u_t=(t/s)X_s/X_t$，这证明了 (1) 首式。即使先固定 $t$ 再移动 $i$，也只用同一张初图。

## 再在另一枚外根加场

用步长 $r$ 的网格取 $z$，$5s/4\le |z|_\infty\le 7s/4$。从 $x$ 出发进入 $Q_s$ 的路至少碰到 $c s/r$ 座 $Q_r(z)$。将 (2) 用于 $v=x,i=y$，尺度改为 $r$。因 $Q_{3r}(z)\subset Q_{2s}$，可以在右边最后的最大值用 (1) 首式，得到
$$
 (s/r)\,\mu_{xy}\{\gamma\cap Q_s\ne\varnothing\}
       \lesssim A_L(r)D(s,t)(s/r)^3G(x,F)G(y,F)/u_r .
$$
这给出 (1) 次式。允许两根重合，零步桥不会落在所计事件上。带外端读数振幅时，两次线性化分别保留相应根的一次因子。

## 两项推论

* 不加增长或极限假设，任给 $\epsilon>0$，
  $$
     \max_{i\in Q_{2s}}G(y,i)\lesssim_\epsilon s^\epsilon G(y,F),
     \qquad
     \mu_{xy}\{\gamma\cap Q_s\ne\varnothing\}
        \lesssim_\epsilon s^\epsilon G(x,F)G(y,F)/u_s .             \tag{3}
  $$
  取 $L$ 固定，$t=r=\lfloor s/(100L)\rfloor$。只需[滑动红外](../../infrared/scale.md)的固定倍率比较与[单根次幂上界](../column/height.md)的 $\epsilon/2$ 版本。余下有界半径直接用有限点比较。具体地，第一项只需 $G(y,i)\le |Q_{3s}|G(y,F)$。第二项可对 $Q_s$ 的单点命中求和，用[命中与同点标记](../../large-charge/twotrail.md)和复 Wick 支付 $\sum_{i\in Q_s}G(x,i)G(y,i)$ 的固定倍数。
* 若 $X_t/X_s\lesssim(t/s)^{1+\eta}$，$\eta>0$，并且按盒方差归一的磁场没有高斯弱聚点，则 (3) 中的 $s^\epsilon$ 可全部去掉。事实上取 $L$ 充分大，直接在 (2) 中使用[无全列的单根上界](../column/history.md)。其分母 $g_t=G_\infty(0,t e_1)$ 与 $u_t$ 可比。若该文的磁化限制比本页的 $\sqrt{u_t}$ 小，直接在 (2) 取极限前让 $\lambda$ 更小即可，只需沿无穷小场使用有界常数。这给[两弱端乘积上界](potential.md#结论)的短证。再按[一次有正条件概率的命中](../aperture/product.md#由一次有正条件概率的命中得到时间)及[两弱端的时间矩](../column/history.md#两根外腿的一访与时间)即得普通桥命中常数一致有界。

(1) 至 (3) 比较的是外部已经删弱后的同图二点，不把任意弱根换成全格根。第一项仅给各内点在普通窗均值下的上界。要从 (3) 直接得到一致下界仍需其它输入。
