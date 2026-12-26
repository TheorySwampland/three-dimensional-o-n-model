# 除一个任意点外再删去经单点接入的整张图

**研究推导，待复核。** 有限零场铁磁单位球面图，任意固定 $N\ge3$。设主图 $D$ 含不同的两点 $x,y$。另有一张图 $A$，与 $D$ 的相互作用为
$$
                          s_y\cdot B,\qquad B=\sum_{a\in A} b_a s_a,
                         \quad b_a\ge0 .
$$
$D,A$ 内部的连接都任意。取 $S=\{x\}\cup A$。则[硬命中比较](contraction.md#在一张坐标面上实现)对任意实测试成立，且在 $A$ 中只需一份确定的线性组合 $B$。这里保留点 $y$ 可以在同一个连通块中与 $x$ 有任意多条通路。与[秩一跨割](../continuation/ising/rank.md)的区别是 $D\setminus x$ 同时与 $x$ 及 $A$ 连接，跨割可秩二；$x$ 和 $A$ 之间的分隔点 $y$ 仍在保留区。

## 两份测量

取固定实轴 $e$，用 $X_i=\sqrt2\,e\cdot s_i$ 和协方差 $V$，即点积单位除以 $\alpha=N/2$。删点后用上标 $V^S$ 表原图普通桥避开 $S$ 的质量。若所有 $b_a=0$，只需[单点消元](soft.md#结论)。以下设至少一项严格为正。用下标 $A$ 表只在图 $A$ 上的自由期望，写
$$
 \psi(q)=\mathbb E_A e^{\sqrt q\, e\cdot B},\qquad
 \varphi(s)=\frac{\psi(1-s)}{\psi(1)}
       =\prod_i(1-p_i s),\quad 0\le s\le1,\quad 0<p_i<1 .
$$
此乘积由[非负磁窗的零点乘积](../traceaxis/tilt.md#与普通源相同的交错)得到。具体地 $\psi(q)=e^{c q}\prod(1+\lambda_i q)$，$c=0$ 由正实轴上的增长至多 $e^{\sqrt q\sum b_a}$ 可知，$p_i=\lambda_i/(1+\lambda_i)$。取
$$
             p=\sum_i p_i,\qquad r=\sum_i p_i^2,\qquad
                          t=\frac{p^2}{p-r/\alpha}.
$$
两和有限。对任意 $f$ 支在 $D\setminus x$，有
$$
 \boxed{\quad
          V^S(f,f)\ge
            \min_{a,c\in\mathbb R}
             \mathbb E\left(X_f-aX_x-c\sqrt2\,e\cdot B\right)^2 .
       \quad}                                                        \tag{1}
$$

给定 $D$，$A$ 的配分比是常数 $\psi(1)$，故 $D$ 的边缘不变。对 $s_y$ 所在的单位向量求一、二阶场导数，得
$$
   \mathbb E[\sqrt2\,e\cdot B\mid D]=2p X_y,\qquad
   \mathbb E\operatorname{Var}(\sqrt2\,e\cdot B\mid D)
                          =4(p-r/\alpha).
$$
确实 $\log\psi(|u|^2)$ 在单位向量 $u$ 处的 Hessian 为 $2p I-4r uu^\top$。第二式只对条件方差取无条件期望。令 $V^\circ$ 为只在主图上把 $X_x$ 投影掉之后的协方差，定义
$$
        \mathcal R_t(C)=C-\frac{t\,C_{\cdot y} C_{y\cdot}}{1+tC_{yy}} .
$$
于是 (1) 右边等于 $\mathcal R_t(V^\circ)(f,f)$。由[一硬一软 (2)](soft.md#结论)用到的同一矩阵单调性，它至多是 $\mathcal R_t(V^x_D)(f,f)$，其中 $V^x_D$ 只在主图上算避开 $x$ 的核。

## 从接入图到两份权

在主图上只看避开 $x$ 的路径，若其在 $y$ 的总停留为 $s$，则按原图重算且再避开 $A$，权恰多乘 $\varphi(s)$。这是[实际时间密度](../traceaxis/active.md#普通链的绝对时间)中的未读配分比，积分 $A$ 时 $s_y$ 的平方半径已经变为 $1-s$。因此只需证明 $\varphi(T_y)$ 加权后的 $V^x_D$ 至少是 $\mathcal R_t(V^x_D)$。

固定 $s_x$，按[软剂量的投影](soft.md#在-y-保留方向及一枚源)用 $d=N-1,\ \nu=d/2,\ \alpha=\nu+1/2$，$z\in(-1,1)$ 是 $s_y$ 在 $s_x$ 上的投影，记 $a=1-z^2$。仍使用该文的 $m,D_0,H,\pi$，这里的 $D_0$ 是该文 (3) 的负二阶导。把 (4) 中的 $1-e^{-u s}$ 换成 $1-\varphi(s)$，便得
$$
       (V_D^x-V^S)(f,f)
           = V_D^x(y,y) \int W(a)(m^2-D_0)\,d\pi ,
$$
其中
$$
  W(a)=\nu\int_0^1 (1-v)^{\nu-1}(1-\varphi(av))\,dv
       =\int_0^a (-\varphi'(s))(1-s/a)^\nu\,ds .
$$
此替换合法，因为该文在 $y$ 处逆变换所得的式子已经识别 $T_y>0$ 上的有限测度。也可先对指数函数作有限线性组合，再一致逼近。

置
$$
     \lambda=1/W,\qquad L(a)=\log(a^\nu W(a)),\qquad
       h(a)=\frac{\int_0^1 (1-v)^{\nu-1}(-\varphi'(av))\,dv}
                   {\int_0^1 (1-v)^{\nu-1}\varphi(av)\,dv} .
$$
对 $a^\nu W(a)$ 求导即有
$$
                     L'=h(\lambda-1).
$$
下一节将证两个纯一元的估计
$$
       h\le t,\qquad h'/h\le 1/[2(1-a)]\qquad(0<a<1).             \tag{2}
$$
由此可继续使用[带两份权的方差比较](soft.md#带两份权的方差比较)。确实，$W'>0$，故 $\lambda'<0$。在 $a=1-z^2$ 上有
$$
 C=-\frac{d^2}{dz^2}L(1-z^2)
   =(2h-4z^2h')(\lambda-1)+4z^2 h(-\lambda')
   \ge 4z^2 h(-\lambda') .
$$
在 $z=0$ 时 $C=2L'>0$，其余点也严格正。令 $d\mu=W\,d\pi$，上式给出该文 (6) 所需的界
$$
 \begin{aligned}
   \int\left(\lambda^2-\frac{|d\lambda/dz|^2}{C}\right)d\mu
       &\ge\int\left(\lambda-\frac{W'/W}{h}\right)d\pi
        =1+\nu\int\frac{d\pi}{a h}\\
       &\ge1+\frac1{t V_D^x(y,y)} .
 \end{aligned}
$$
等号用 $W'/W=L'-\nu/a$。在截断区间应用该文 (6) 后的分部积分，再移去截断，就得到
$\int W(m^2-D_0)d\pi\le(\int m\,d\pi)^2/(1+1/(t V_D^x(y,y)))$。故得 (1)。

## 乘积的平均对数导数

先取有限个因子，按相同的有限表计算 $p,r,t$。令 $\varphi_i=\varphi/(1-p_i s)$，$m_i$ 为 $s$ 在 $[0,a]$ 上按密度正比于 $(1-s/a)^{\nu-1}\varphi_i(s)$ 取的均值。则
$$
                      h=\sum_i\frac{p_i}{1-p_i m_i}.
$$
一方面 $m_i/a\le 1/(\nu+1)$，且随 $a$ 不增。在 $s=av$ 的坐标中，前一句用 $\varphi_i(av)$ 递减，后一句用它在增大 $a$ 以后的比值随 $v$ 递减。这给
$$
 \frac{d}{da}\log\frac{p_i}{1-p_i m_i}
         = \frac{p_i m_i'}{1-p_i m_i}
         \le\frac{p_i}{\nu+1-p_i a}
         \le\frac1{2(1-a)} ,
$$
最后用 $\nu\ge1$。求和得 (2) 的第二式。

另一方面，用 $s(1-s/a)$ 乘定义 $m_i$ 的密度求导积分，以 $E_i$ 表对应期望，得
$$
  1=\frac{\nu+1}{a}m_i+
       E_i\!\left[s(1-s/a)\sum_{j\ne i}
                           \frac{p_j}{1-p_j s}\right].
$$
以 $s$ 加权后，$1-s/a$ 的均值至少为 $\nu/(\nu+2)$，仍用 $\varphi_i$ 递减。因此
$$
 \frac1{m_i}\ge \nu+1+\frac{p-p_i}{3}
          \ge \alpha+p_i-\frac rp .
$$
末步用 $r/p\ge p_i^2/p$ 及
$$
    p_i-p_i^2/p-(p-p_i)/3
       \le p_i(1-1/\sqrt3)^2\le 1/2 .
$$
于是
$$
     h=p+\sum_i\frac{p_i^2}{1/m_i-p_i}
                 \le p+\frac{r}{\alpha-r/p}=t ,
$$
完成 (2)。由 $\sum_i p_i<\infty$，原乘积以及需要的各阶导数在 $[0,1]$ 上一致收敛，有限表逼近即可。

允许 $A$ 有任意多点，此处把它的影响保留在一份单点时间上。若 $A$ 同时接到主图的两处，未读配分比还会涉及那两处的相对角，以上一元权不再直接适用。
