# 实倾斜的复荷读数与局部协方差锥

沿用[两种荷源的计数协方差](../center-plane/charge.md)的有限图。自旋分为 $z_i=T_i+\mathrm i Z_i$ 以及 $u_i\in\mathbb R^{N-2}$。边作用为
$$
 J_{ij}\operatorname{Re}(z_i\bar z_j)+u_i^{\mathsf T}L_{ij}u_j,
                   \qquad J_{ij}\ge\|L_{ij}\|_{\rm op},
$$
单点指数为
$$
        q_i z_i+p_i\bar z_i+b_i\cdot u_i-u_i^{\mathsf T} H_i u_i ,
          \qquad q_i,p_i\ge0,\quad b_i\ \text{实},\quad H_i\succeq0 .
$$
记 $\langle\cdot\rangle$ 为归一化积分，协方差为双线性形式。读数中 $z,\bar z$ 可以不成对。先对平面内的角积分，则这类读数在系数、其余分量都为实数时给出实数，而配分函数严格正。

## 任意两点的上界

对任意实向量 $a\in\mathbb R^{N-2}$，置
$$
                  n_i(a)=z_i+2a\cdot u_i-|a|^2\bar z_i .
$$
则包括 $i=j$，对任意两个向量 $a,b$ 都有
$$
             \boxed{\quad
               \operatorname{Cov}(n_i(a),n_j(b))\le0 .
             \quad}                                                   \tag{1}
$$
允许在任一点改用 $-\bar z$，由缩放并令 $|a|\to\infty$ 得到。也允许把每个读数换成这些读数的非负线性组合，即
$$
                 \alpha z_i+2a\cdot u_i-\delta\bar z_i,\qquad
           \alpha,\delta\ge0,\qquad |a|^2\le\alpha\delta .
$$
特别地，对任意这种读数 $B$，或不同点的这类读数之和，
$$
 \boxed{\quad
   |\operatorname{Cov}(u_i,B)|^2
        \le [-\operatorname{Cov}(z_i,B)]\,
                      \operatorname{Cov}(\bar z_i,B) .
 \quad}                                                               \tag{2}
$$
左侧为实向量的欧氏范数平方。事实上 (1) 作为 $a$ 的二次多项式恒不正，取最大值得 (2)。常数在单点无场图上可取等。

## 三分量的幂零矩阵

先设 $N=3$，$u_i$ 是单个纵向分量。在[三分量稳定逼近](../continuity/heisenberg.md#二态矩阵的拼接)中，写 $R=|0\rangle\langle1|$，$D=R^{\mathsf T}$，$\sigma^3=\operatorname{diag}(1,-1)$。现在对任意实数 $a$ 加入一个两态作用
$$
 S_a=R+\mathrm i a\sigma^3+a^2 D,\qquad
              e^{tS_a}=I+tS_a ,
$$
因为 $S_a^2=0$。其多仿射核为
$$
           1+xy+t(y+\mathrm i a)(1-\mathrm i a x).
$$
对 $x,y,t$ 都在开右半平面时此核不为零，因
$$
 \frac{1+xy}{(y+\mathrm i a)(1-\mathrm i a x)}
              =\frac1{y+\mathrm i a}+\frac{x}{1-\mathrm i a x}
$$
的两个加数都在开右半平面。虽然引入了非实系数，矩阵乘积的逐位收缩与取迹仍保持右半平面稳定或给出零，所用的对数导数证明不要求实系数。

在原逼近中把所有正负荷源暂留作变量，此外在两点各加一组上述作用，自变量分别为 $t,v$，倾斜系数为 $a,b$。各点取 $m$ 个量子位，正负荷生成元分别用 $2R,2D$ 在这些位的均值，新增生成元用 $2S_a,2S_b$ 的均值。对每个固定 $m$ 用正时间步的 Lie 乘积，再乘各点全对称投影后取迹。单点负平方项由[同点平面作用](../longitudinal-zero/localization.md#稳定性适用范围)实现。所得多项式不恒为零，因为把全部荷源和新增变量置零后有严格正的迹。

现在将全部荷源和 $t,v$ **同时**乘 $-\mathrm i$，从开右半平面稳定转为开上半平面稳定。再对每个量子位用同一个对角相似变换，令 $R\mapsto \mathrm iR,D\mapsto-\mathrm iD$。边作用、实纵场及置换投影保持不变。两种荷的生成元分别变成 $2R,-2D$，而
$$
             -2\mathrm i S_a\ \longmapsto\
                          2R+2a\sigma^3-2a^2D .
$$
因此变换后的多项式有实系数。把正荷变量取为 $q_i$，负荷变量取为 $-p_i$，恢复原图的正负荷权。由[实稳定多项式的二阶符号](../center-plane/charge.md#全图的二阶符号)，在 $t=v=0$ 时对 $t,v$ 的对数混合偏导非正。这一步的实特化点不必在正象限内，函数值非零即可。

先让 Lie 步长趋零，再让 $m$ 趋无穷。新增生成元的量子平均在经典极限给出 $n_i(a)$ 和 $n_j(b)$。具体地，对任意固定阶的乘积，反复使用同一量子位的项只占 $O(1/m)$，其它项在对称子空间的相干向量中给出对应经典自旋的乘积。每个新增生成元在固定参数紧集上范数一致有界，因此沿用[经典极限](../continuity/heisenberg.md#对称子空间与经典极限)的逐项收敛即可。当 $i=j$，仍保留两组不同的新增变量。传递混合偏导得到三分量的 (1)。

## 原分量数

对于 $N\ge4$，给定全部 $u$，先做平面内角积分。把插入 $n_i(a)$、$n_j(b)$ 及两者之积后的积分分别除以无插入积分，得实连续函数 $F,G,H$。确实，分母是严格正的角积分，每一项代入平面荷后都是实数。若 (1) 存在严格反例，令 $m$ 为当前记录边缘下 $F$ 的均值，则 $H-mG$ 的均值为正。逐点应用[高斯观测定位](../longitudinal-zero/localization.md#一个球体)，保持 $F$ 的均值并使 $H-mG$ 的均值不减，仍有严格反例。

按[完整弦的坐标式](../longitudinal-zero/localization.md#球面图的应用)，在每一点写
$$
 u_i=P_i+r_i d_i X'_i,\qquad z_i=r_i z'_i,\qquad
       |d_i|=1,\qquad r_i^2=1-|P_i|^2 .
$$
所得三分量仍满足边强条件和场的条件。原读数变成
$$
 n_i(a)=2a\cdot P_i+
    r_i\left[n'_i(a\cdot d_i)
              -\big(|a|^2-(a\cdot d_i)^2\big)\bar z'_i\right].
$$
常数项不影响协方差，方括号是已处理的非负线性组合。若定位到单点，按同页用负平方权使 $X'_i\to0$，或在 $r_i=0$ 时直接使用常数。于是与三分量的 (1) 矛盾。$N=2$ 时只需三分量的负平方极限。

## 荷伸缩与混合项

在[只在右端放负荷](null.md#只在右端放负荷)的例子中，记左端面为 $L$、右端面为 $R$，用 $A_S$ 表示读数 $A_i$ 在点集 $S$ 上的和。对其余轴中一根 $X$ 加 $tX_L$。正负荷分别为 $q,p$，其中 $p=(s/2)\mathbf1_R$，$q=p+w$，$w$ 支在中段，$t,s>0$。还留一根未受场的轴 $Y$，且各边各向同性。令 $K_{ij}=\langle Y_iY_j\rangle$。定义
$$
 U_i=\langle z_i\rangle=2(Kp)_i,\qquad
 V_i=\langle\bar z_i\rangle=2(Kq)_i,\qquad
 m_i=\langle X_i\rangle=t(K\mathbf1_L)_i .
$$
最后一个等式用 $X,Y$ 转动。用 $P$ 表示对数配分，且 $s$ 变化时先令 $w$ 固定。则
$$
 \boxed{\qquad
       |\partial_s m_i|^2
          \le -\partial_s(U_i/s)\ \partial_s(s V_i).
 \qquad}                                                             \tag{3}
$$
事实上同时改变 $s$ 与全部荷的相对伸缩。将 $q$ 乘 $s$、$p$ 除以 $s$，记录边缘和 $m$ 不变，$U,V$ 变成 $U/s,sV$。这时负荷固定，正荷导数为 $s\mathbf1_R+w\ge0$。对导数读数使用 (2) 即得 (3)。特别地 $U_i/s$ 不增，$sV_i$ 不减。若 $w=w(s)$ 且 $s w(s)$ 各分量不减，相同结论仍成立，导数使用全导数。

(3) 对任意非负组合的 $m,U,V$ 也成立，因为 $B$ 固定时 (2) 可在不同 $i$ 间用三角及 Cauchy 求和。故
$$
 |t s\partial_t\partial_s P|^2
          \le -t^2 s^2\ \partial_s(U_L/s)\ \partial_s(s V_L).          \tag{4}
$$
代入 $U_L/s=K(L,R)$、$s V_L=s^2 K(L,R)+2sK(\mathbf1_L,w)$，这里 $K(L,R)=\mathbf1_L^{\mathsf T}K\mathbf1_R$。对 $0<a<b$ 积分还得
$$
 \bigg(\int_a^b |\partial_s m_L|\,ds\bigg)^2
       \le (U_L(a)/a-U_L(b)/b)\,(bV_L(b)-aV_L(a)).
$$
这只使用端点值。$V_L$ 中含有中段正荷所生的无符号读数，因而即使 $U_L$ 很小也不能直接丢弃 $V_L$ 一因子。
