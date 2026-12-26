# 轻微倾斜软墙，把环境偏置局限于一个亚线性峰球

**研究推导，待复核。** 沿用[软墙峰谱](../drift/offset.md)及[贴墙记录](../drift/edge.md)的三维临界自由 XY。取 $R^{-\sigma}D_R\to0$ 的格距列，取规范二点极限，$\nu$ 为[正质量和零质量的总谱](../drift/top.md)，允许另有接触项。减小正数 $\sigma,\eta$ 使贴墙记录的条件成立。令
$$
    \lambda=R^{-1+2\eta},\qquad H=\lceil R^{1-\eta}\rceil,\qquad
    d=\lceil R^{1-\eta/4}\rceil,\qquad \alpha=R^{-\eta/8}.
$$

## 一个共用法向

有一列确定性法向 $n=n_R=(1,s,t)$，$|s|,|t|\le\alpha$，可要求坐标有理无关。取 $V(w)=\lambda\mathbf1_{\{n\cdot w\ge0\}}$，在有限自由盒 $Q_N$ 从平方半径一启动[根闭迹删除](../drift/soft.md)，记时刻一的状态为 $q$。磁窗 $\ell_f(x)=\mathbf1_{\{|x'|\le LR\}}f(-x_1/R)$ 仍按原坐标选取，$f,g\in C_c^\infty((0,\infty))$。以
$$
        A_q(f,g)=\frac{\lambda}{2X_R}
                     \sum_{x,y}\ell_f(x) U_0^q(x,y)\ell_g(y)
$$
记该图的单点二荷核，保留各腿的半径因子。则
$$
    \boxed{\quad
    \lim_{L\to\infty}\limsup_R
       \left|\lim_{N\to\infty}\mathbb E A_q(f,g)
            -\int\mathcal Lf(m)\mathcal Lg(m)\,d\nu(m)\right|=0.
    \quad}                                                         \tag{1}
$$
若 $\nu\ne0$、$f\ge0$ 且不恒零，固定充分大的 $L$，记 $\mathbb P_f$ 为按 $A_q(f,f)$ 偏置的 $q$ 的律。以下两步给一份新律 $\mathbb P_f^\circ$。

1. 按
$$
       \frac{\lambda}{X_R}\sum_{x,y}\ell_f(x)\ell_f(y)
                  T_0 e^{-V\cdot T}\,d\Pi^1_{xy}(\gamma)          \tag{2}
$$
   归一后取普通桥。只保留实际时间 $T^\circ_w=T_w\mathbf1_{\{|w|\le d\}}$。
2. 从 $1-T^\circ$ 启动同一个根闭迹过程，将一单位时间中删除的总时间记为 $D$，输出 $1-D$。

有
$$
          \boxed{\qquad
           \lim_R\limsup_{N\to\infty}
           \|\mathbb P_f-\mathbb P_f^\circ\|_{\rm TV}=0 .
          \qquad}                                                  \tag{3}
$$
法向不依赖 $f,g,L$。只在选峰时用了微小倾角，证明不用非坐标方向的镜像等式。若 $\nu$ 有两个以上支撑点，按[单点二荷矩阵的亲和度 (3)](../drift/offset.md#余下的一个环境比较)，两枚不同法距的磁窗在 (3) 的输出中仍须保持正的可分辨性。因此尚需判断峰球内的时间表在这次随机删除后能否保留远端信息。

## 定量选择

先在一条固定的有限步列上令 $M$ 为访问集，$M\subset Q_{AR}$。将 $s,t$ 在 $[-\alpha,\alpha]$ 独立均匀抽取，写
$$
      F(s,t)=\max_{w\in M}(w_1+s w_2+t w_3),\qquad
      C_n=\{w\in M:n\cdot w\ge F(s,t)-2H\}.
$$
有
$$
       \Pr\{\operatorname{diam} C_n>d\}
                \lesssim \frac{AR H}{\alpha d^2}
                \lesssim A R^{-3\eta/8}.                            \tag{4}
$$
事实上只要第二、三坐标的跨度都不超过 $d$，第一坐标的跨度至多 $2H+2\alpha d<d$。固定 $t$，若第二坐标跨度超过 $d$，取 $b=8H/d$，则凸函数 $F(\cdot,t)$ 的步长 $b$ 前后差商之差至少 $d-4H/b=d/2$，因为两枚近极点各自给一条支撑直线的近似。该差非负，在整个区间上的积分至多 $C b A R$，由斜率界及两端长度 $b$ 的余项即可。交换两坐标得到 (4)。

原格全空间取有限测度 $X_R^{-1}\sum_{|y|\le B R}\mu_{0y}$。其总质量至多 $C B^2$，对 $A\ge 4B$，越出 $Q_{AR}$ 的质量至多 $C B^3/A$，由六面触面和滑动红外。取 $B=R^{\eta/128},\ A=R^{\eta/16}$，两个误差 $C B^3/A$ 与 $C B^2 A R^{-3\eta/8}$ 都趋零。故可选有理无关的 $n_R$，使 $\operatorname{diam} C_n>d$ 的质量趋零。这一次选取对任意固定大小的端点窗口都可使用。

## 按倾角重写最高层

把第一端移到原点，第二端记为 $y$。在对原始端点求和时，此次平移确定了一枚标记位置 $z$。任意有限步列上的软峰权为
$$
 W(z)=\lambda T_z\exp\left(-\lambda\sum_{w:\ n\cdot w\ge n\cdot z}T_w\right).
$$
因不同点的高度互异，按高度依次求指数差，得到
$$
     e^{-\lambda}\left(1-e^{-\lambda\sum T_w}\right)\le
                       \sum_z W(z)\le1.
$$
这是因为 $T_z\le1$。距最高高度超过 $H$ 的点的权重和，其给定步列的期望至多 $e^{-c\lambda H}$。确实，如有这样的点，最高高度以下宽度 $H$ 内至少有 $\lfloor H\rfloor$ 个不同点，因最近邻一步在此法向的改变量至多一。对这些点的累计时间用[穿带估计](../drift/soft.md#穿过厚带)即可。

先固定 $T>0$，计算
$$
  B_{R,T}^{n}(f,g)=\frac1{X_R}\sum_{|y'|\le TR}
         \int\sum_z W(z) f(z_1/R)g((z_1-y_1)/R)\,d\mu_{0y}.
$$
自动有 $|y_1|\le C_{f,g}R$。令 $m_1=\max_{w\in M} w_1$。上式与将权重和改为 $f(m_1/R)g((m_1-y_1)/R)$ 相差 $o(1)$。确实，先限 $M\subset Q_{AR}$，$A$ 固定充分大，按六面上界只付 $C_{T,f,g}/A$。凡距倾斜最高高度不超过 $H$ 的点都满足 $0\le m_1-z_1\le H+4\alpha AR$，故由光滑性可移动两窗。只在 $f(m_1/R)\ne0$ 时需将总权重换成一，此时路径至少有 $c_f R$ 个不同点，余项由穿带估计和 $\lambda\to0$ 控制。最后送 $A\to\infty$。

这个替换后的式子正是[只取最高层 (3)](../drift/top.md#先只取最高层)的量。由[根闭迹换序](../drift/soft.md#先取路径或先取环境)，先送 $N\to\infty$ 后的 $\mathbb E A_q(f,g)$ 是同一个软峰和式，但切向限制为 $|z'|,|y'-z'|\le LR$。对非负窗，上界为 $B_{R,2L}^{n}$。当 $L>2T+2$，下界为 $B_{R,T}^{n}-C_{T,f,g}/L$，因为遗漏路径必出到横向距离 $(L-T)R$。先送 $R$，再送 $L,T$，得到 (1)。一般实窗用线性组合。

## 从带缩到球

仍先送 $N\to\infty$。对 (2) 的未归一测度，把第一端平移到原点，因为 $\sum_z W(z)\le1$，由 (4) 后的法向选择和最高高度下方的指数尾，除去 $o(1)$ 质量后，标记点在最高高度以下 $H$ 内，且 $\operatorname{diam} C_n\le d$。平移回标记点为零，全部 $M\setminus Q_d$ 均满足 $n\cdot w<-H$。还可要求 $|M|\le X_R R^\eta$，由[抽中桥的访问点数](../drift/edge.md#抽中桥的访问点数)的同一求和，因为只用总权至多一。归一化分母由 (1) 有固定正下界。

对这样的步列，用完整 $T$ 开始第二步正好得到 $\mathbb P_f$。将 $1-T$ 换成 $1-T^\circ$，只在 $n\cdot w<-H$ 的至多 $|M|$ 个点改变，较大初态在这些点为一。令 $l=\lfloor H/8\rfloor$。从任一这样的 $w$ 出发的根闭迹要进入杀死区，必先触到 $w+Q_l$ 的一面。故从较大初态开始，在 $w$ 的预期总消耗至多
$$
             C\,[l^{-\epsilon/2}a_l+l^{-\epsilon}a_l^2 |M|],
$$
由[任意历史的触面界 (4)](return.md#把旧图翻到另一侧)逐面使用，$\epsilon$ 为该文的指数。有限体积时可先限路径在固定大盒中，使 $w+Q_l\subset Q_N$。把较大初态在 $Q_N$ 外恢复到一并补齐所有边，只会增大根闭迹离开 $w+Q_l$ 的概率，因同点总质量不变，留盒权下降。故估计对上述穷竭成立。

最后用[记录的单边比较 (1)](../drift/edge.md#记录的单边比较)，逐点相加后得 $O(u+u^2)$，其中 $u=R^{4\eta-\epsilon/2}D_R$，已取 $\sigma+4\eta<\epsilon/2$。与去掉的例外合并即得 (3)。
