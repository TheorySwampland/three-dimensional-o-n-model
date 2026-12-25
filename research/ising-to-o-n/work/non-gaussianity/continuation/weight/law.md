# 带场表上的条件谱、似然和磁化

**研究推导，待复核。** 在[纵向预测](apply.md)的设定、子列与场强范围 (1) 下，即 W 及可积二荷纪录，$t\to\infty$，$N=3,4$ 时 $\eta t=O(1)$，一般固定有限 $N\ge3$ 时 $\eta t^2\to0$。$M$ 的零场方差为一。先以实场 $tM$ 从原模型抽取整张 $k$ 色平方振幅表 $a$，记其律为 $\pi_t$，$1\le k<N$。以下改变条件图中的场时保持这张表。

## 结论

写 $Z_a(h)=\mathbb E_0[e^{hM}\mid a]$，令 $\lambda_j$ 为[条件零场 Lee–Yang 权重](../report/spectrum.md#结论)，即 $Z_a(h)=\prod_j(1+h^2\lambda_j/2)$。令
$$
          u_j=t^2\lambda_j/2,\qquad y_j=\frac{u_j}{1+u_j},\qquad
          \nu_t=\frac{2}{t^2}\sum_j y_j\delta_{y_j}.
$$
则在 $\pi_t$ 概率下，
$$
 \boxed{\begin{aligned}
       t^{-2}\log Z_a(tz)&\to z\qquad(\Re z>0),\\
       \nu_t&\Longrightarrow
                     \frac{\mathbf1_{0<y<1}\,dy}{\pi\sqrt{y(1-y)}} .
 \end{aligned}}                                                      \tag{1}
$$
首行在开右半平面紧集上一致且含全部固定阶导数，对数在正轴取实值。第二行是按条件磁化加权的反正弦分布，未把全体零点等权抽样。$Z_a$ 是同一份表从**零场**算起的配分比。特别 $V_a=\operatorname{Var}_0(M\mid a)\to\infty$ 于 $\pi_t$ 概率，而 $\mathbb E_{\pi_0}V_a=1$。

记 $\ell_t=d\pi_t/d\pi_0$，则
$$
  \boxed{\qquad
       t^{-2}\log\ell_{zt}\longrightarrow
                  z-z^2/2\quad\text{于 }L^1(\pi_t)
                       \qquad (0<z<\infty).
        \qquad}                                                      \tag{2}
$$
所以 $D_{\rm KL}(\pi_t\Vert\pi_{zt})/t^2\to(1-z)^2/2$，也包括 $z=0$。在此尺度上只观测振幅表即可保留改变实场大小的全部首阶相对熵，尽管不能用它辨认整场符号。

## 一个由复源模界得到的刚性引理

给定任意一列确定性表和场强 $t\to\infty$，令 $P(z)=t^{-2}\log Z_a(tz)$。只须
$$
                       P'(1)\to1,\qquad P''(1)\to0                 \tag{3}
$$
就有首行的结论。确实，
$$
          P'(z)=\int_{[0,1]}\frac{z}{1+(z^2-1)y}\,d\nu_t(y).
$$
总质量为 $P'(1)$，故导数在右半平面为正规族。在正轴，$0\le P(1)\le P'(1)$ 由凸性和 $P(0)=0$ 得到。于是任取解析聚点 $P_*$，都有
$$
    \Re P_*(x+\mathrm i y)\le P_*(x),\qquad
                0\le P_*(x)\le x P_*(1)\quad(0<x<1)
$$
其中第一个不等式对所有 $x>0,y\in\mathbb R$，直接来自实随机变量矩母函数的模界。

若 $P_*$ 不是仿射，在 $1$ 处减掉常数和线性项后，首个非零 Taylor 项由实凸性及 (3) 必为 $c(z-1)^m$，$c>0$，$m\ge4$ 偶数。取 $z=1+r\exp(2\pi\mathrm i/m)$。则
$$
    \Re P_*(z)-P_*(\Re z)
           =cr^m\big(1-\cos^m(2\pi/m)\big)+O(r^{m+1})>0
$$
对充分小 $r>0$ 成立，矛盾。故 $P_*$ 仿射，斜率一，在实轴趋零时函数值也趋零，即 $P_*(z)=z$。这一步无需另假设条件图的纵向方差对场强单调。

## 在实际带场表上使用

由[场强与方差估计](middle.md#结论)及[极点推广](pole.md)，物理 $\operatorname{Var}_t M\to1$，且 $\mathbb E_t M/t\to1$，后式直接由单窗乘积的 $O(dt^2)$ 相对误差得到。因此
$$
 P'(1)=t^{-1}\mathbb E_t[M\mid a]\to1\quad\text{于 }L^2(\pi_t),
 \qquad
 P''(1)=\operatorname{Var}_t(M\mid a)\to0\quad\text{于 }L^1(\pi_t)
$$
用[纵向预测 (2)](apply.md)。由确定性引理即得 (1) 首行，可用反证法从概率有正底的坏事件中选取同时满足 (3) 的确定性序列。由上面的积分公式，任一极限测度 $\nu$ 必有
$$
        \int \frac{d\nu(y)}{1+w y}=(1+w)^{-1/2}\qquad(w>-1).
$$
在零点求导确定所有矩，紧区间上唯一，代 $y=\sin^2\theta$ 即验证 (1) 的密度。又 $V_a=\int(1-y)^{-1}d\nu_t(y)$，先截断再取极限得其依概率发散。

$P(z)$ 在正实轴每个固定紧段上由 $C P'(1)$ 控制，故收敛也在一阶范数。物理 $\log R(tz)/t^2\to z^2/2$ 用单窗乘积，两者相减即为 (2)。相对熵结论取 $z=1$ 的式子减任意 $z$ 的式子。

## 与原有单层判据的关系

取 $N=3,4$ 的方窗主磁读数，$t=r/\eta$，$r>0$ 固定。若同时采用[单层实验](../trace/posterior.md#单层实验)的假设及同一临界态与子列，文中的 $\ell_r$ 即这里的 $\ell_{r/\eta}$。由 (1)、(2)，
$$
 \begin{gathered}
  \log\ell_t=(1/2+o_{\pi_t}(1))\,t^2,\qquad
  K_a=\sum_j y_j^2=(1/4+o_{\pi_t}(1))\,t^2,\\
  A_a=\sum_j(\log(1+u_j)-y_j)=(1/2+o_{\pi_t}(1))\,t^2 .
 \end{gathered}
$$
其中 $K_a/t^2=\int y\,d\nu_t/2$，$A_a/t^2=P(1)-P'(1)/2$。于是
$$
          \eta\ell_t\to\infty,\qquad
          \frac{\eta\ell_t}{(1+K_a)^{1/4}}\to\infty
                              \quad\text{于 }\pi_t\text{ 概率}.       \tag{4}
$$
这与[原充分条件 (1)](../trace/posterior.md#单层实验)及[曲率放宽版 (7)](../trace/score.md#保留辅助场积分还能放宽似然门槛)所需的趋零恰好相反。这是 W 和可积纪录下对证明方法的限制。两个充分条件都没有被证明为必要条件，(4) 不推出双层压力多出正质量，也不推出 W 本身矛盾。

两份表都落入一个零场概率为 $O(\eta^2)$ 的事件，单凭这个概率不能排除该事件在辅助场积分中占满质量。例如取两份都满足 $\log\ell_{r/\eta}\ge r^2/(4\eta^2)$ 的事件，在相同 $r$ 的带场表下概率趋一，零场概率至多 $e^{-r^2/(2\eta^2)}$。要让事件不依赖辅助场参数，取任意 $0<r_0<r_1$，固定用 $\ell_{r_0/\eta}$，两份的门槛均用 $r_0^2/(4\eta^2)$。对每个 $r\in[r_0,r_1]$，由 (2) 取 $z=r_0/r$ 得到同样的趋一结论，故在区间上按任意固定概率密度积分也成立。要对付实际的双层余迹还需要用它的具体结构。
