# 平衡场下两份同形的振幅协方差核

**研究推导，待复核。** 用[平衡场分割](split.md)的 $N=3,4$、W 和 $1<\rho<3/2$ 的可积纪录。磁窗 $f$ 按 $(f,f)_G=1$ 归一，$I=\{i:f(i/R)>0\}$。沿该页的 $F,G_1,J,H,w_i$ 和同一个选集
$S=\{i:c_i^F(\sigma)\ge c_i^{G_1}(\sigma)\}$，定义
$$
         \nu_s(i,j)=w_iw_j C_{ij}(s),\qquad
               K_f(x,y)=f(x)G(x-y)f(y) .
$$
$\nu_s$ 逐项非负，$K_f$ 的积分为一。可以用[方差控制](budget.md#一次分配)的 $\delta=1$。更一般地允许任一正可预测速率，只要求逐点 $\lambda_i(Cw)_i\le w_i$ 且 $\mathbb E\sum w_i^2/\lambda_i(\sigma)\le C$。先对固定场强 $t$ 取格距极限，再送 $t\to\infty$。取 $T\downarrow0,\ D/T\to0$，$\sigma$ 为独立均匀的 $[0,T]$ 中时刻。也可取保持下文原图极限的对角列。

## 结论

将格点集合 $E$ 连同各自的缩放格胞视为连续集合 $E^*$。有
$$
    \sup_{E,D'\subset I}
     \left|\nu_0(E,D')-\int_{E^*\times(D')^*}K_f(x,y)\,dx\,dy\right|
                                                   \longrightarrow0 .
                                                                    \tag{1}
$$
对报告前给定且 $\log(2+|\mathcal D|)=o(1/T)$ 的任意集合族 $\mathcal D$，在 $E,D'\in\mathcal D$ 上一致，依概率有
$$
 \boxed{\begin{aligned}
    \nu_\sigma(E\cap S,D'\cap S)&=p'\nu_0(E,D')+o(1),\\
    \nu_\sigma(E\setminus S,D'\setminus S)&=p\,\nu_0(E,D')+o(1),\\
                         \nu_\sigma(S,S^c)&=o(1).
 \end{aligned}}                                                       \tag{2}
$$
特别允许报告以后任取一个预定 $o(1/T)$ 块分区中的若干块之并。两侧都保留了同样的空间协方差形状，只有总质量系数不同。下一页把它用于[后验选点对携带的信息](entropy.md)。

## 确定集合和原图

$F_E,G_{1,E},J_E$ 为将各磁窗换成 $f\mathbf1_E$ 的版本，减去各自场下的均值。$H_E$ 保留原系数在 $E$ 上的部分，场源本身不变。在所有确定集合上同时有
$$
 \begin{aligned}
   \|J_E-H_E\|_2&=o(1),\\
   \operatorname{Cov}(F_E,F_{D'})&=p'\nu_0(E,D')+o(1),\\
   \operatorname{Cov}(G_{1,E},G_{1,D'})&=p\,\nu_0(E,D')+o(1).
 \end{aligned}                                                       \tag{3}
$$

先固定 $t$。对于任意格距依赖的集合列，可再抽取 $\mathbf1_{E^*}$ 在共同大盒内弱星趋于 $0\le v\le1$，$D'$ 同时抽取。零场的两枚磁腿和两枚振幅的协方差定标核分别在 $L^1$ 趋于 $G$ 和常数倍 $K$，由[分离极限](../tensor/apply.md#结论)、[普通增长](../twoplane/regular.md#结论)及 $2\rho<3$。这里采用两变量格胞常扩张，近对质量用轴值求和。故线性读数中的任意一份集合指示可在零场 $L^2$ 中用 $v$ 的光滑逼近替代，误差取先送格距、再提高逼近精度的上极限。核先用矩形简单函数作 $L^1$ 逼近即可看出这一点。固定高矩由磁矩和[张量盒和](../../large-charge/tensorhardy.md#结论)控制，按 Hölder 及磁窗指数矩可把替代带到固定 $t$ 的场下 $L^2$。

因此[场下公式 (3)](../longitudinal/variance.md#只需单个颜色平面上的连通式)对这些列也成立，在极限中用 $fv$ 和 $hv$，其中 $h=f/(G*f)$。$J_E-H_E$ 的二范数极限至多 $C/t$，而 $\nu_0$ 相对 $K_f$ 的双线性偏差至多 $C/t^2$，常数一致于 $v$。磁窗协方差直接按平移后的高斯场计算。对可能违反上界的集合列应用上述抽取即得 (1)、(3)。

## 后验下的统一矩控

对所有给定历史后任取的集合，$F_E,G_{1,E},H_E$ 的后验中心化四阶矩有同一个依概率有界的上界。对 $H_E$ 用[两个递增函数的凸比较](table.md#可在另一块乘任意磁词)，故只须控制 $H$。其原图四阶矩在上述极限下一致有界。确实按[全色磁链](../polar/all.md#恢复全部含磁腿的词)展开固定 $t$ 场下的张量累积量，二至四阶中每一阶只多一项 $O(t^2)$，因为含磁腿的连通块恰有两根磁腿，一阶均值恒为零。再按 $H$ 的每槽 $1/t$ 缩放即可。展开指数尾用张量固定高矩与普通磁指数矩。由条件 Jensen 得后验结论。

对磁窗，给定历史后在同一块的实轴上加 $u f\mathbf1_E+v f\mathbf1_{I\setminus E}$，取 $u,v\in[-1,1]$，系数沿用原磁窗规范。$t$ 充分大时所有格点场仍然非负。对数配分关于 $u,v$ 的混合二阶导数是两窗协方差，非负。给定振幅用同轴角比较，再用振幅格条件即可，见[带场比较](../spur/lock.md#第一枚根不能单独消失)。报告只额外给逐点振幅权。分别在 $[0,1]^2$ 及 $[-1,0]^2$ 积分，于是后验中心化以后，单块磁窗在 $+1$ 和 $-1$ 的矩母函数都不超过全窗的相应值，因为补窗的中心矩母函数至少为一。全窗的中心指数矩依概率有界，由原图磁高斯极限、固定实场指数矩收敛及条件 Jensen 得到。故上述四阶界成立。

对于 $P$ 是固定有界个上述读数的和或差，系数有界，注意
$$
    \frac{1-|\mathbb E_\sigma e^{izP}|^2}{z^2}
       =\operatorname{Var}_\sigma P+
            O\big(z^2\mathbb E_\sigma|P-\widehat P_\sigma|^4\big)
$$
由两个独立后验副本相减。对每个固定 $z\ne0$，用[有界试验 (5)](budget.md#全部函数的小时间上界)于特征函数实虚部，对所有确定候选作并集界，再令 $z\to0$。因此在 $\mathcal D$ 及其两两配对上，所有这些读数的后验方差与协方差都和原图相差 $o_{\Pr}(1)$，误差一致。这个论证没有在随机选出的 $S$ 上使用并集界。

## 同一个分割

取 $S$ 如开头。两块递增函数的协方差非负，且逐点 $0\le c_i^{F_E}\le c_i^F,\ 0\le c_i^{G_{1,E}}\le c_i^{G_1}$。展开方差得
$$
 \begin{aligned}
   &\operatorname{Var}_\sigma(F_E-H_{E\cap S})+
        \operatorname{Var}_\sigma(G_{1,E}-H_{E\setminus S})\\
   &\hspace{8mm}\le\operatorname{Var}_\sigma(J_E-H_E)
                +2\sum_i w_i\min(c_i^F,c_i^{G_1})(\sigma).
 \end{aligned}
$$
末项的期望由创新协变差和逆速率费用至多 $C\sqrt{D/T}$。右侧对所有候选一致依概率趋零。将 $I$ 也加入候选，第一、二行由 (3) 和条件 Cauchy 得到，最后一行由总质量减去两份同侧质量得到。这证明 (2)。
