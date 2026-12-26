# 两条支线读取边缘的二原子形状

**条件定理，研究推导待复核。** 沿用[半径边缘的下界](rim.md)及其符号。这一页把整条抛物线换成两条支线。结果对每一种给定的标准二原子分布都给出近似出现的下界，同时将半径下界提高四分之一次幂。

设 $\sigma$ 为[光面形状](../modular/shape.md)，它在正半径重数空间 $\mathcal V$ 上取值于均值零、方差一的概率测度。写 $r_Y=\sqrt{1-Y^2}$，对 $-1<Y<1$ 记
$$
 \begin{split}
          D_Y(\sigma)&=\int (|Y+r_Y z|-1)^2\,d\sigma(z),\\
          \beta_Y&=\frac{1+Y}{2}\delta_{(1-Y)/r_Y}
                         +\frac{1-Y}{2}\delta_{(-1-Y)/r_Y}.
 \end{split}
$$
$D_Y$ 非负有界，为零当且仅当 $\sigma=\beta_Y$。对任意紧区间 $K\Subset(-1,1)$，存在 $c,C>0$，使 $T$ 充分大、$\tau\in\mathbb R,\ L=|T-i\tau|$ 时
$$
 \boxed{\qquad
       \int_K
          \frac{dY}{\langle u(\tau+iT),e^{-cT D_Y(\sigma)}
                                           u(\tau+iT)\rangle}
                      \le C\,L^{1+2a+2\Delta}/T .
       \qquad}                                                      \tag{1}
$$
因此
$$
           \boxed{\quad
            \|u(\tau+iT)\|\ \gtrsim\,
                      T^{3/4} L^{-1/2-a-\Delta} .
                  \quad}                                            \tag{2}
$$
对一次的实际内截锥，由谱序也有 (2)，未把形状搬到内截锥。

特别地，取任意固定的 $Y_0\in(-1,1)$。例如在 $\tau=0$，存在 $C_0>0$ 使
$$
 \left\|\mathbf1_{\{D_{Y_0}\le C_0\log(T)/T\}}u(iT)\right\|^2
                        \gtrsim_{Y_0} T^{-2a-2\Delta-1/2}.           \tag{3}
$$
这里逼近的是完整形状。确实按离两原子最近者移动各点，平方移动费用至多 $D_Y/r_Y^2$，再由均值约束，两份原子权的误差至多 $C_K\sqrt{D_Y}$。

## 两条相切楔

取
$$
              l_\pm(y)=\pm2y-1,\qquad F(y)=2|y|-1.
$$
按[楔的最大值公式](../action/horizon.md)，$\mathcal A_F$ 是这两个楔代数的交。上页[两枚实测试](rim.md#两个贴在锥外的小窗)可以原样使用，且 $\eta_L\in E(\mathcal A_F')$。具体地，对于符号 $\sigma_i=\pm1$，对应反楔在该页坐标上只要求
$$
                  h_i>(1+s_i)(t_i-\sigma_i)^2.
$$
这由 $\kappa$ 足够小保证。

先说明[同一跳跃下界](rim.md#跳跃读数)可将 $Y$ 扩大到任意指定的 $K$，并对任意非负实光滑 $k$ 取
$$
                    |\mathcal J|\ge c L^{5/2}\int_K k(Y)\,dY .
                                                                    \tag{4}
$$
只须在 $s_y=s_z=1,\ v=-1,\ t_i=\sigma_i,\ h_i=0,\ r=r_Y$ 重新检查几何。此处 $D_y^*=4(1-Y),\ D_z^*=4(1+Y)$，
$$
       r\partial_r A=1,\qquad
       \partial_v A=\frac1{2(1-Y^2)},\qquad
       \partial_{h_i} A= -1/D_i^* .
$$
另外 $s_{xi}=4(1-\sigma_iY)-(1-Y^2)>0$，$x$ 的时间仍最大。两根互离，且在 $K$ 上有共同正余量。故缩小固定的 $c_0,\kappa$ 后整段都可采用原估计。$k$ 未受微分且只需非负，所以 (4) 的常数不依赖 $k$。

## 半径投影细分

在[上页的实向量](rim.md#一次向量与外部实测试)中改用 $\mathcal A_F$ 的模平移。除以 $p$ 后，相移为
$$
           p^{-1}P_F=2\int |Y+\widehat R z|\,d\sigma(z)-1
$$
于 $\widehat R>0$，在零半径为 $2|Y|-1$。因此 $p^{-1}P_F\le1$ 的部分同样落在 $E(\mathcal A_F)$，这用[共轭保持光面谱](../action/horizon.md#取交与取并)和 $v<-1$。在其余部分，
$$
                  \int |Y+\widehat R z|\,d\sigma(z)>1 .
$$
由均方得 $\widehat R>r_Y$，写 $\widehat R=r_Y e^l$。于是
$$
        \int (|Y+\widehat R z|-1)^2\,d\sigma(z)
                             \le r_Y^2(e^{2l}-1).
$$
利用范数三角不等式把 $\widehat R$ 换成 $r_Y$，在 $l\le1$ 有 $D_Y\le C l$。$l\ge1$ 时用 $D_Y\le4$ 即可。故在上页径向像 $e^{-\zeta l}u(\tau+iT)$ 中，按每一形状只须保留 $l\ge c' D_Y$。记
$$
             p_Y=\langle u(\tau+iT),e^{-2c'T D_Y}u(\tau+iT)\rangle.
$$
在 (2) 那一步的 $L^2$ 径向范数平方至多 $p_Y/(2T)$。因此由上页 (3) 的输出范数上盖，
$$
      |\mathcal J|^2\le C L^{6+2\Delta+2a} T^{-1}
                                           \int_K k^2 p_Y\,dY .
$$
与 (4) 比较可取 $k$ 逼近 $1/p_Y$。因 $u$ 非零且 $D_Y$ 一致有界，固定 $T,\tau$ 时 $p_Y$ 有正下界，故这种逼近合法，给出 (1)。

## 对所有二原子参数平均

对任一固定形状有
$$
                 \int_K e^{-cT D_Y(\sigma)}\,dY\le C_K T^{-1/2}.
                                                                    \tag{5}
$$
确实 $D_Y$ 是 $r_Y^2$ 乘 $z$ 到两点集 $\{(1-Y)/r_Y,(-1-Y)/r_Y\}$ 的平均距离平方。两原子在 $K$ 上分别为正、负，且都随 $Y$ 严格下降，速度有统一正下界。故两个参数的两点集之间的最小距离至少为 $c_K|Y-Y'|$。取 $L^2(\sigma)$ 的三角不等式有
$|Y-Y'|\le C_K(\sqrt{D_Y}+\sqrt{D_{Y'}})$。对每个次水平集估计直径，再按层积分便是 (5)。由 (1)、Cauchy 和 (5)，
$$
             c_K T L^{-1-2a-2\Delta}
                     \le \int_K p_Y\,dY
                     \le C_K T^{-1/2}\|u(\tau+iT)\|^2,
$$
得到 (2)。

最后，$K$ 取含 $Y_0$ 于内部的闭段。在 (1) 内限于 $|Y-Y_0|\le T^{-1/2}$，必有一个这样的 $Y$ 满足 $p_Y\gtrsim T^{1/2} L^{-1-2a-2\Delta}$。由 $\sigma$ 的二阶矩，
$D_{Y_0}\le2D_Y+C_K/T$。取 $\tau=0$，在 $D_{Y_0}>C_0\log(T)/T$ 上的指数权可压到该下界的一半以下，得 (3)。
