# 每一固定整荷及其倍荷的同温度下界

研究推导，待复核。三维最近邻零场铁磁 XY，取全格自由极限。假设 $\beta_\chi<\beta_c$。位置兼表单位荷，写 $c(B)=\langle z^B\rangle_\beta$，$C_B=\cos(B\cdot\theta)$，$G_m(v)=c(m(v-o))$，$g_m(R)=G_m(R e_1)$，其中 $o$ 为原点，$m$ 为正整数。$|v|$ 表最大范数。

## 结论

在开温带内几乎每个 $\beta$，同时对每个固定 $m\ge1$ 和所有充分大的整数 $R$，写 $x=R e_1,\ y=R e_2$，有
$$
 \boxed{\begin{aligned}
   c(m(x+y-2o))G_m(x-y)&\ge
                c_{\beta,m}\,\frac{R\,g_m(R)^4}{\log^{12+m}(2R)},\\
   \sqrt{g_{2m}(\lfloor R/\log(2R)\rfloor)}
        &\ge c_{\beta,m}\,\frac{R\,g_m(R)^2}{\log^{12+m}(2R)}.
 \end{aligned}}                                                     \tag{1}
$$
若 $m=1$，第二行左侧的自变量可以换成 $\lfloor R/8\rfloor$。原有[荷二全尺度下界](../../../ising-to-o-n/work/infrared/harmonic.md#结果)用一段温差，允许取到端点，本页在开温带内用同一温度，保留了指定三点和任意固定次数的谐波。

写
$$
   a_m^+=\limsup_{R\to\infty}\frac{-\log g_m(R)}{\log R},
   \qquad
   a_m^-=\liminf_{R\to\infty}\frac{-\log g_m(R)}{\log R}.
$$
分开取上、下极限，均有
$$
      \boxed{\qquad
       a_{2m}^\pm\le4a_m^\pm-2,\qquad
       a_{2^j m}^\pm\le4^j(a_m^\pm-2/3)+2/3 .
       \qquad}                                                      \tag{2}
$$
这是因为第二行 (1) 的自变量取遍全部充分大的整数，且对数之比趋一。没有假定连续场标度或任何指数的存在性。

## 轴值和第一步差分

对任一整数荷表 $B$，由[双副本乘积下界](../../../ising-to-o-n/work/infrared/charged.md#证明)
$$
       c((j+1)B)c((j-1)B)\ge c(jB)^2 c(B)^2
$$
递推得 $c(mB)\ge c(B)^{m^2}$。故在开温带的固定紧区间上，由[普通下界](../../../ising-to-o-n/work/infrared/inverse.md#结论)有 $G_m(v)\ge c_m (1+|v|)^{-3m^2/2}$。上界 $G_m(v)\le g_m(|v|)$ 只须沿一根达到最大坐标的轴用正转移联合谱，将横向相位取模。

以 $\cos(m\theta_o)$ 为中心化读数，[单点预测 (1)](../../../ising-to-o-n/work/continuity/prediction.md#结论)给 $g_m(2D)\le C(l/D) g_m(2l)$，$D\ge l\ge1$。这里用自由态的平移混合和格点反射正性。轴值不增且对数凸，取大整数 $B$ 得 $g_m(BR)\le g_m(R)/2$，故
$$
        g_m(R-1)-g_m(R)\ge c\,g_m(R)/R .                            \tag{3}
$$
此外，轴值和面对角值 $b_m(R)=G_m(R(e_1-e_2))$ 都满足
$$
       f(t)\asymp_{\beta,m} f(R)
                         \qquad(|t-R|\le R/\log(2R)).
                                                                    \tag{4}
$$
确实取对数，一步下降至多 $C_{\beta,m}\log(2R)/R$，由不增、凸性和刚才的多项式下界即得。面对角值的对数凸性用过点面 $v_1-v_2=n$ 的反射 Cauchy–Schwarz，比较原点和 $-(e_1-e_2)$ 两处同一谐波，就有 $b_m(n+1)^2\le b_m(n)b_m(n+2)$。有界性给不增。

## 远荷对真键的逐点响应

记
$$
   P_t=m(t e_1-t e_2),\qquad e=o-e_1,\qquad
   H(t,w)=\operatorname{Cov}_\beta(C_{P_t}, C_{e+w}),
$$
其中 $e+w$ 只在这里表示两端一起平移 $w$ 的格边。由 Ginibre，$H(t,w)\ge0$。对二进 $M$ 有
$$
      \sum_{M/2\le t\le4M}\sum_w \frac{H(t,w)}{b_m(t)}
                               \le C_{\beta,m} M\log^3(2M).          \tag{5}
$$
这里及下文温带断言均按可数个紧区间取满测集。对每个 $t$，先在有限自由盒积分对应的对数温度导数，再用 Fatou。由多项式下界，内和的温度积分至多 $C_m\log(2+t)$。按 $t$ 相加，Markov 和二进可和性给 (5)。

令 $M\le R\le2M$，$\ell=\lfloor c R/\log(2R)\rfloor$。在 $|t-R|\le\ell,\ |w|\le cR$ 上，对 $H(t,w)$ 使用[分离解析图 (1)](../../../ising-to-o-n/work/ward/flux/chart.md#结论)中允许一般有界局部插入的版本。只须在两个远点各放一个 $m$ 次谐波，另放一个两点支撑的余弦，取实虚组合即可。故可用次数 $C_m\log(2R)$ 的四元多项式，误差取为 $R^{-20-2m^2}$。依[非负插值 (3)](../xy/direction.md#在多项式小的量级上插值)的证明，在每个坐标用次数平方控制导数，得到
$$
 H(R,0)\le C_{\beta,m}\frac{\log^9(2R)}{R^4}
       \sum_{|t-R|\le\ell,\ |w|\le cR}H(t,w)+C R^{-20-2m^2}.
$$
对四个变量付出八次对数，缩短 $t$ 区间再付一次。用 (4)、(5) 及下界，有
$$
                H(R,0)\le C_{\beta,m}
                             R^{-3}\log^{12}(2R)\, b_m(R).            \tag{6}
$$

还需将 $e$ 改成同一键的 $m$ 次谐波。用[局部荷增强 (6)](../../../ising-to-o-n/work/xy-threshold/rank.md#在一个长键插入下移动局部测试)取 $L=\log(2R)$ 得
$$
   0\le\operatorname{Cov}(C_{P_R},C_{me})
        \le C_{\beta,m}L^{m-1} H(R,0)^{1-1/L}
        \le C'_{\beta,m}R^{-3} L^{11+m} b_m(R).                     \tag{7}
$$
最后一步先代入上界再取幂，$b_m(R)$ 的多项式下界足够。这里增强只在一条真键上进行，$\exp(\beta C_e/L)$ 的第 $m$ 个谐波系数至少为 $c_{\beta,m} L^{-m}$。

## 三点行列式与反射

在[四荷行列式 (3)](../../../ising-to-o-n/work/xy-threshold/rank.md#两对任意一荷)中用 $mx,my,mo,m e_1$ 作四列。该恒等式只用四个总荷相同，故允许同取 $m$。有
$$
 \big|G_m(x)G_m(y-e_1)-G_m(x-e_1)G_m(y)\big|^2
    \le 2\operatorname{Cov}(C_{P_R},C_{me})
                                 c(m(x+y-o-e_1)).
$$
左边由 $G_m(y-e_1)\le g_m(R)$ 和 (3) 至少为 $c g_m(R)^4/R^2$。末项按[有限移荷](../../../ising-to-o-n/work/infrared/sharpness/charge.md#移动有限个单位荷)把 $e_1$ 的 $m$ 个单位移到 $o$，只付固定倍数。代入 (7) 即得 (1) 第一行。

令 $h=\lfloor R/\log(2R)\rfloor$，取面对角镜面 $v_1+v_2=h$，将 $o$ 与 $x,y$ 分开。由[同号整荷的反射 (6)](mirror.md#分离的两组荷)，有
$$
     c(m(x+y-2o))^2
           \le 2^{m^2} g_{2m}(h)\, g_m(R-h)^2 .
$$
事实上 $o-o^*$ 的最大范数为 $h$，其余两段均为 $R-h$。由 (4) 和 $b_m(R)\le g_m(R)$，得到 (1) 第二行。$m=1$ 的改进直接改用[逐腿反射 (1)](../../../ising-to-o-n/work/large-charge/pointmirror.md#反射和链)，其右端至多 $C \sqrt{g_2(\lfloor R/8\rfloor)} g_1(R)$。

(2) 仍允许高荷指数次二次增长，单凭这个上界还不能排除开温带。
