# 角边高斯报告的正关联近似

**研究推导，待复核。** 在[角边的 Poisson 报告](reverseedge.md)的有限图设定中，可以把首事件前的观测换成普通高斯报告。给定报告以后的圆周边因子中，会出现负二次项。以下构造一个满足格条件的替代律，误差只按实际读取的边数累计，与未读图的大小无关。

## 结论

各色块维数仍至多二。设所读的每一条边的原铁磁强度在固定区间 $[j_0,j_1]$，$j_0>0$。只在这些边上，给定真实自旋以后，独立观察
$$
                dO_w=w\,ds_w+dB_w(s_w),\qquad
   w=s_{i,A}\cdot s_{j,A}\quad\text{或}\quad s_{i,B}\cdot s_{j,B}.
$$
$s_w$ 是这份报告的累计精度，$B_w$ 是独立标准布朗运动。允许可预测选择时钟并与逐点振幅报告交错。每份精度至多 $\tau$，在 $|O_w|=j_0/2$ 时停止该份。设所有候选边与色块对的总数为 $L$。则在任意报告前缀的后验 $\pi$ 上，存在一份替代律 $\widetilde\pi$，满足
$$
          \boxed{\qquad
          \left\|\log\frac{d\widetilde\pi}{d\pi}\right\|_\infty
             \le C L\exp\{-c\tau^{-1/4}\log(1/\tau)\}.
                         \qquad}                                   \tag{1}
$$
此处 $\tau$ 充分小，常数只依赖于 $j_0,j_1$。替代律下，两角图给定振幅后独立，振幅满足 FKG 格条件。任意两组非负磁窗对的块内点积，同一色块内的协方差非负，不同色块间的协方差非正。也允许[两开关](../cascade/switch.md#两个相反方向的开关)的先验，此时两个开关与振幅仍有联合格条件。替代律可分别在每个时刻构造，不要求由同一个过程给出。若不预停 $O_w$，碰到上述门槛的概率至多 $C L e^{-c/\tau}$，直接用 $|w|\le1$ 和布朗运动的最大值界。

## 有限个较小边强的带号和

固定一处所读角边，置 $J=J_{ij}+O_w$，$s=s_w$，故 $J$ 在固定正区间内。写 $z=w=r x$，$r$ 为两端本色块的半径乘积，$x$ 为两角向量的点积。原边权与报告似然的乘积为
$$
                     K(z)=e^{Jz-s z^2/2}.
$$
取 $m=\lfloor c_0\tau^{-1/4}\rfloor$，$c_0$ 稍后取小。存在带号测度 $\sigma$，支在 $[J/2,J]$ 内有限多个点，使
$$
 \begin{aligned}
        \widetilde K(z)&=e^{Jz}+\int e^{t z}\,d\sigma(t),\\
        \|\sigma\|_{\rm TV}&\le e^{Csm^4}-1,\qquad
     \sup_{|z|\le1}|\widetilde K(z)-K(z)|
                                 \le C e^{-c m\log m}.             \tag{2}
 \end{aligned}
$$
具体取 $t_l=J(3+\cos(\pi l/m))/4$，$0\le l\le m$，记 $R_l$ 为这组节点的 Lagrange 基多项式。令
$$
               \sigma\{t_l\}
                  =\sum_{k=1}^{\lfloor m/2\rfloor}
                              \frac{(-s/2)^k}{k!}R_l^{(2k)}(J).
$$
对任意 $a\ge1$，$R_l^{(a)}(J)$ 乘 $(-1)^l$ 非负，直接对 $\prod_{i\ne l}(t-t_i)$ 在右端点求导即可。将带交替号的 $R_l$ 求和就是 $T_m(4t/J-3)$，其中 $T_m(\cos u)=\cos(mu)$。故
$$
        \sum_l |R_l^{(a)}(J)|
                  =(4/J)^a T_m^{(a)}(1)\le (4m^2/J)^a .
$$
末步由 $(1-u^2)T_m''-u T_m'+m^2T_m=0$ 在一处逐次求导得到，相邻导数在一处之比为 $(m^2-i^2)/(2i+1)$，$i$ 为较低的阶数。因此有 (2) 中的总变差界。由多项式插值，$\widetilde K,K$ 在 $z=0$ 直到 $m$ 次的 Taylor 系数全同。二者在复圆 $|z|=\sqrt m$ 上的模至多 $C e^{C\sqrt m+C s m}$，Cauchy 估计即得余项。特别取 $c_0$ 足够小，$\|\sigma\|_{\rm TV}$ 可小于任给的固定正数。$\widetilde K$ 在 $[-1,1]$ 严格正，且在零处的 Taylor 系数全部非负。

## 两个不同指数的交叉项

沿用[两份圆周角的记号](reverseedge.md#两份圆周角的正定核)。写
$$
      u=\cos\alpha,\quad v=\cos\beta,\quad z_0=\sin\alpha\sin\beta,
                  \quad x=uv+z_0,\quad y=uv-z_0 .
$$
对两个强度 $t,t'\in[J/2,J]$，令 $p=t+t'$，$b=|t-t'|$。在 $\widetilde K(rx)\widetilde K(ry)$ 及相应的半份导数差里，对两个指数的次序取平均，分别得到
$$
 \begin{aligned}
      H_{tt'}&=e^{p r u v}\cosh(b r z_0),\\
      D_{tt'}&=z_0\,e^{p r u v}
             \left[\frac p2\cosh(b r z_0)
                    +\frac b2\,u v\,\frac{\sinh(b r z_0)}{z_0}\right].
 \end{aligned}
$$
半份导数差的约定是
$\tfrac12[(\partial_r\widetilde K(rx))\widetilde K(ry)-\widetilde K(rx)(\partial_r\widetilde K(ry))]$，零分母用连续值。按正定核的次序有
$$
      0\preceq H_{tt'}\preceq C e^{2J r uv},\qquad
      0\preceq D_{tt'}\preceq C J z_0 e^{2J r uv}.                  \tag{3}
$$
这里视作 $\alpha,\beta$ 两变量的核，特别 $z_0$ 自身也是正定核。

设 $\rho=b r$。只须证明
$$
 \begin{aligned}
    \cosh(\rho z_0)&\preceq e^{2\rho}\cosh(\rho u v),\\
    u v\,\frac{\sinh(\rho z_0)}{z_0}
                      &\preceq e^{2\rho}\sinh(\rho u v).
 \end{aligned}                                                       \tag{4}
$$
下面同时看两式，分别取 $\epsilon=0,1$。右侧去掉 $e^{2\rho}$ 后，是以
$$
              p_k(u)=u^\epsilon
                \frac{\rho^{k+\epsilon/2}(u^2)^k}{\sqrt{(2k+\epsilon)!}},
                   \qquad k\ge0
$$
为特征的核 $\sum_k p_k(u)p_k(v)$。左侧是把 $(u^2)^k$ 改成 $(1-u^2)^k$。设 $\rho>0$，令 $p_k$ 为一组正交规范基。先保留前面的 $u^\epsilon$，只对 $u^2$ 这个变量求导，得到向前移一档的算子，权为
$$
                 \frac{\rho k}{\sqrt{(2k+\epsilon)(2k+\epsilon-1)}}
                                    \le \rho,\qquad k\ge1 .
$$
故将这个变量平移一的算子范数至多为 $e^\rho$，反号是等距。评价向量的平方范数由右侧核在对角的值给出，有限。因此把基换成上述平移反号后的函数，核至多增为原来的 $e^{2\rho}$ 倍。这也证明左侧各项正定。$\rho=0$ 直接取限。把 (4) 乘以正定核 $e^{p r uv}$，再用 $p+b\le2J$ 和指数级数的逐项比较，得到 (3)。

## 换回整图

在两份角积分中，用测度 $(\delta_J+\sigma)^{\otimes2}$ 对 (3) 的核积分。其中主项恰为 $e^{2J r uv}$ 和 $J z_0 e^{2J r uv}$。其余带号项的总变差至多为 $2\|\sigma\|_{\rm TV}+\|\sigma\|_{\rm TV}^2$，取 $c_0$ 小至这个数乘 (3) 的常数小于一。于是两份核积分都正定。按[角比较](reverseedge.md#角比较与振幅密度)，不同边径向导数的协方差、径向导数同余弦的协方差及余弦间协方差均非负。同一边的对数半径二阶导仍用 $\widetilde K$ 的非负 Taylor 系数。若所读的是一维块，(2) 亦使 $\widetilde K'(z)>0$ 在 $[-1,1]$ 上成立，因 $J$ 有正下界，故等效符号耦合非负且随半径递增。

因此将全部已读角边逐条换成 (2) 的核，便有首节所列格条件与符号。若有外点的磁场边则不换，仍是普通的铁磁指数边。每项原边权 $K$ 有统一正下界，故 (2) 的误差对全部边求和并计入归一，得到 (1)。

例如 $J_{ij}$ 固定，$L=O(R^3)$，$\tau\lesssim R^{-\epsilon}$，式 (1) 的右侧便小于任意固定负幂。对格点磁窗及固定次多项式使用时，哪怕先取确定性的格点绝对上界，只要该上界至多是 $R$ 的一个固定幂，同样可忽略这份误差。高斯报告相比首事件前的 Poisson 报告允许连续更新条件协方差。这里还没有从观测费用得到排除 W 的下界。
