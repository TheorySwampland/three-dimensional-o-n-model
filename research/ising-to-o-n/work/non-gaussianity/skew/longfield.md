# 两根纵轴有大场时的开关与一份不可忽略的报告噪声

**研究推导，待复核。** 取固定整数 $N\ge4$。这是一种试图处理[终时条件 (2)](../slow/leaner.md#只用一次末端比较)的辅助试验，实轴不带 $\sqrt2$。可在给定其余 $N-4$ 根真实轴后保留两个二维块的格条件，并让一份未给定其余轴的终时误差降至 $O(t^{-2})$。但这里的先验和报告信号的大小随 $t$ 改变，不能直接代入原终时条件。

## 一次旋转

任意有限零场球面铁磁图，取四根互异实轴 $X,Z,Y,W$，磁窗 $f\ge0$ 满足 $\mathbb E_\mu X_f^2=1$。先按 $e^{tZ_f+tW_f}$ 改变原图自旋律，再按
$$
        A=\cosh(u X_f),\qquad B=\cosh(vY_f),\qquad
      d\nu_t(P=p,Q=q,s)\propto e^{tZ_f+tW_f} A^p B^{1-q}\,d\mu(s)
$$
取两个开关。$p,q\in\{0,1\}$，$u,v>0$ 固定，$t\ge1$。读数 $H$ 允许任意使用 $X,Z,Y,W$ 以外的全部真实轴、$a_i=X_i^2+Z_i^2$、$b_i=Y_i^2+W_i^2$ 及独立随机数。开关状态不直接给出。对任一这样的记录，
$$
 \boxed{\begin{aligned}
      \limsup_R
         \operatorname{Var}_{\nu_t}(\mathbb E_{\nu_t}[P\mid H])
                                      &\le C_u/t^2,\\
      \limsup_R
         \operatorname{Var}_{\nu_t}(\mathbb E_{\nu_t}[Q\mid H])
                                      &\le C_v/t^2.
 \end{aligned}}                                                     \tag{1}
$$
此处仅需一列有限图上的 $X_f$ 及实指数矩趋向标准高斯及相应矩，$t$ 固定时先取图极限。沿零场磁四阶亏损趋零的列即满足，见[实方向根式](../traceaxis/tilt.md#与普通源相同的交错)。

令 $\mu_t$ 是仅按纵场倾斜的归一律，设
$$
        \delta=\sqrt{t^2+u^2}-t,\qquad
        \epsilon=\sqrt{t^2+v^2}-t .
$$
给定 $H$，在 $\mu_t$ 下，$A^p B^{1-q}$ 的条件均值恰为
$$
           \mathbb E_{\mu_t}\!\left[
                     \exp(p\delta Z_f+(1-q)\epsilon W_f)
                                              \ \middle|\ H\right].
$$
这是在两个平面内分别转动所有顶点，$H$ 保持不变。故在 $(P,Q,H)$ 上可以等价地先用 $e^{p\delta Z_f+(1-q)\epsilon W_f}$ 取代上述开关乘子，再按 $\mu_t$ 归一。这个新联合律中给定全部自旋后开关的条件均值分别为
$$
          g(\delta Z_f),\qquad g(-\epsilon W_f),
                   \qquad g(x)=e^x/(1+e^x).
$$
由条件 Jensen，(1) 左边受两个函数在新律的方差控制。格距极限后两根纵轴的原分布是独立的 $\mathcal N(t,1)$，分别再乘 $1+e^{\delta Z_f}$、$1+e^{\epsilon W_f}$ 并归一，故两方差上界由 $|g'|\le1/4$ 及 $\delta\le u^2/(2t),\ \epsilon\le v^2/(2t)$ 给出。新联合律下两开关的无条件协方差也趋零。所以对任意上述 $H$，
$$
       \liminf_R\mathbb E_{\nu_t}
                  \operatorname{Cov}_{\nu_t}(P,Q\mid H)
                       \ge-C_{u,v}/t^2 .                            \tag{2}
$$
此外，若 $H$ 是给出全部旁色轴以后再对 $a$ 作逐点似然的报告，则给定 $H$ 后两开关协方差非负。事实上 $b$ 已由 $a$ 确定，两角图中开关仅使同一正场强增加。开场比例关于本块振幅递增，由圆周 Ginibre，故适用[两块的格条件](../cascade/switch.md#两个相反方向的开关)。

## 报告能达到该量级

为核对 (2) 的代价，取三维最近邻球面、偶周期磁化率端点、W 及可积二荷的纯牛顿纪录，$G(x)=1/|x|$。写 $\phi$ 为 $f$ 对应的连续磁窗，$G(\phi,\phi)=1$，令 $p_*=G\phi$。对一枚固定的非负非零光滑紧支测试 $w$，取
$$
             D_R=\frac1{m_R}\sum_i w(i/R)(a_i-2/N).
$$
给出一份报告 $H_t=D_R/t+\xi$，$\xi$ 是独立标准实高斯。则
$$
       \limsup_{t\to\infty} t^2
              \limsup_R\mathbb E_{\nu_t}
               \operatorname{Cov}_{\nu_t}(P,Q\mid H_t)<0 .           \tag{3}
$$
这里没有预先给旁色。只给一枚报告，不是同时给出逐点噪声的终时试验。

用上节已替换开关乘子的表示。令 $\Phi_j$ 为独立的中心牛顿场。按[真实平方的投影](../thickness/square.md#总平方半径为一时)，在 $\mu_t$ 的极限中
$$
    D_R\ \Longrightarrow\
          \alpha\sum_j l_j P(\Phi_j)(w)
              +\alpha t\left[l_Z\Phi_Z(wp_*)+l_W\Phi_W(wp_*)\right]
              +\tfrac\alpha2 t^2(l_Z+l_W)\int w p_*^2 ,
      \qquad l_j=\mathbf1_{\{X,Z\}}(j)-2/N .
$$
$P(\Phi)={:}\Phi^2{:}/2$，$\alpha=1/\sqrt2$，磁窗按普通实轴的单位使用。上式将两根纵向磁窗的均值移到 $t$，其余不动。新的两个因子 $1+e^{\delta Z_f},1+e^{\epsilon W_f}$ 在格距极限后令 $t\to\infty$，相对各自均值在任意固定阶平均范数趋一。

扣去确定项以后，$H_t$ 的极限为
$$
           H_\infty=\xi+\alpha\left[
                        l_Z\Phi_Z(wp_*)+l_W\Phi_W(wp_*)\right].
$$
同时，将两个开关条件胜率各自定心后乘 $t$，极限分别为
$$
             c_u\Phi_Z(\phi),\qquad -c_v\Phi_W(\phi),
                \qquad c_x=(x^2/2)g'(x^2/2)>0.
$$
这些收敛都可带任意固定阶矩，由固定场实指数矩和高斯 Taylor 公式。对给定 $H_t$ 的预测乘积也可取这一极限。具体地，在每个报告值 $y$ 上，分子分别是相应随机量乘 $\varphi(y-D_R/t)$ 后的平均，分母是同一标准正态密度 $\varphi$ 的混合平均。定心的确定平移可先从 $y$ 一同扣去。弱收敛与高矩给出分子分母在紧区一致收敛，极限分母处处正，尾部由条件 Jensen 和四阶矩截断。

因而 (3) 左侧实际上等于
$$
          \frac{c_u c_v\,\alpha^2 l_Z l_W
                  (\int w p_*^2)^2}{\operatorname{Var}H_\infty}<0 .
$$
这说明只凭开关在大场下的预测方差小，还不能把终时误差压到小于有效信号的量级。要处理[原来的逐点终时报告](../slow/leaner.md#只用一次末端比较)，还须使用它所保留而这里的一枚报告舍去的资料。
