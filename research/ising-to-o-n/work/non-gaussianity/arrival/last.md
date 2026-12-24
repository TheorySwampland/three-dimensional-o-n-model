# 多级同号窗中最远的单腿可换回上一层

**研究推导，待复核。** 使用[磁振幅相同](ratio.md)的三维最近邻、固定有限 $N\ge3$、周期磁化率端点 $\beta_*$、W。取可积二荷牛顿纪录
$$
           r\ll t\ll s,\qquad A_t/A_r\to1,\qquad A_s/A_t\to1 .
$$
不要求 $c_r,c_t,c_s$ 彼此可比。先送偶周期热力学极限。设 $p$ 是在 $r$ 尺度取样的非负光滑概率窗，按**总质量一**规范，$z_p=\sum p_i z_i$，$z_i=s_i^1+\mathrm i s_i^2$。外窗 $v_d$ 均在 $d$ 级固定环带，按 $V(0,v_d)=1$ 规范。$v_t$ 是光滑非负窗，$v_s$ 是任意非负窗，允许取一格点。

## 结论

另给固定 $k-1$ 枚非负负端窗 $u_1,\ldots,u_{k-1}$，每枚均支在 $O(t)$ 盒中，满足
$$
             V(p,u_j)\lesssim 1,\qquad
                             g_t\sum_i u_j(i)\lesssim1 .
$$
例如取 $r$ 到 $t$ 之间任意固定个数的中间纪录及其各自的光滑外窗，允许重复。则
$$
        \boxed{\quad
          \left\langle z_p^k
               \Big(\prod_{j<k}\bar z_{u_j}\Big)
                   (\bar z_{v_s}-\bar z_{v_t})\right\rangle\to0 .
              \quad}                                                \tag{1}
$$
这些量只用 $V(0,v_d)=1$ 的单位，没有除以可能趋零的多臂系数。证明让带 $k$ 枚根腿和 $k-1$ 枚反号端的局部读数穿过空带。它在 $t$ 尺度的普通二阶矩可以任意大，只需六个方向的反射范数。

在 $k=2$ 取 $u_1=v_t$，得
$$
          \frac12\langle z_p^2\bar z_{v_t}\bar z_{v_s}\rangle
                    =\frac{c_t}{c_r}+o(1).
$$
若另有按大小排列的一组相隔倍率趋无穷的可积二荷牛顿尺度 $t_j\gg r$，各有 $A_{t_j}/A_r\to1$，则在任何固定有限组的光滑外窗上
$$
       1-\tfrac12\langle z_p^2\bar z_{v_{t_i}}\bar z_{v_{t_j}}\rangle
             = 1-\frac{c_{t_{\min(i,j)}}}{c_r}+o(1).
                                                                    \tag{2}
$$
对角项来自[双弱质量](ratio.md#结论)。因而这个正半定型中不同尺度间的相邻增量两两渐近正交。若取全部系数收敛的共同子列，令
$$
             F(x_1,\ldots,x_m)
                =\lim\left\langle
                      e^{z_p+\sum_j x_j\bar z_{v_{t_j}}}
                              \right\rangle ,
$$
则在复紧集上一致收敛，由同号 Rayleigh 的指数上界。对 $j<m$，
$$
       \partial_{x_{j+1}}F(x_1,\ldots,x_j,0,\ldots,0)=
       \partial_{x_j}F(x_1,\ldots,x_j,0,\ldots,0).
$$
这是 (1) 逐阶给出的等式，允许有任意多个较近端。它本身不能将最高层的两枚同号端都换下去。

## 先识别普通磁窗外势

令
$$
       U=\frac{z_p^k\prod_{j<k}\bar z_{u_j}}{\sqrt{g_t}},
       \qquad D=\left\langle z_p^k
                           \prod_{j<k}\bar z_{u_j}\bar z_{v_t}\right\rangle .
$$
$D$ 有界，由同号 Rayleigh 对固定 $z_p$ 及非负反号标签逐根取导即可。读 $U$ 的实部或虚部时，中心化由总荷一给出。

给实光滑紧支窗 $l$，支撑离开定标原点，记 $l_t(i)=t^{-3}l(i/t)/g_t$。由[双弱质量及极化](ratio.md#结论)，
$$
  V(p,l_t)=\int l(x)G(x)\,dx+o(1),\qquad
  \tfrac12\langle z_p^2\bar z_{l_t}\bar z_{l'_t}\rangle
       =\frac{c_t}{c_r}\int lG\int l'G+o(1) .
$$
磁规范和这里的总量规范相差 $\sqrt{g_r}$ 及 $\sqrt{g_t}$，每个外腿的 $W$ 正好补上。故对 $a=l_t-(\int lG)v_t$，
$$
        q_p(a)^2=2 V(p,a)^2-\tfrac12\langle z_p^2\bar z_a^2\rangle\to0 .
$$
$u_j$ 的 $q_p$ 一致有界，因非负腿可舍去末项。由[固定正源估计 (2)](../reconnect/trace.md#只用非负的固定正荷源)，
$$
       \langle U\,\bar z_{\sqrt{g_t}l_t}\rangle
                         =D\int l G+o(1) .                         \tag{3}
$$
这一论证只对正源固定的方向取差。没有把 $p$ 本身改成有号方向。

## 正间隙的反射范数

在距原点 $K t$ 的六个坐标镜面上，$K$ 固定充分大，$U$ 两个实分量的反射范数一致有界。在反射平方内，总荷筛选只留原表与其共轭镜像。每种异号配对若在同侧，则必为 $p,u_j$ 一对，费用 $O(1)$。跨镜的 $p,p$ 对费用 $O(g_t)$，$u_i,u_j$ 对费用 $O(1/g_t)$，因为都跨越正距，且按总量计费。跨镜 $p,u_j$ 为同号，不能配在一起。故每个配对中 $p,p$ 跨对数比 $u_i,u_j$ 跨对数恰多一。用[多标签交换 (4)](../../large-charge/labelexchange.md#多标签交换)固定阶逐根取出，须付的 $g_t$ 恰好与 $U$ 的规范相抵。

## 把零动量差分用在这个读数上

说明[磁通量 (3)–(6)](flux.md#任意盒内读数的两个极限)的适用性。$U$ 换成任一实分量，$X$ 为相应的格点实色，先沿进一步子列取 $D$ 极限。该页 (3) 只要上述六个近镜面反射范数有界，由[穿过正间隙的预测 (1)](../../continuity/prediction.md#结论)即得，其常数可依赖 $K$。其中用内、外尺度 $t,s$。在 $t$ 级距支撑有充分大正间隙处，内端磁窗极限已有 (3)，是常数倍的单极势。点读数由同一反射范数和空带一阶差分一致传递。这里无需在靠近支撑的区域证明内端能量有界。

外端极限按所引文 (4) 第二行仍为单极势。调和性使用 $s$ 级远反射范数 $O(\sqrt{t/s})$，由六面估计可得；点读数及其差分仍是该文的反射估计。取 $K'$ 充分大，在 $K't,s$ 比较[横向零动量差分](flux.md#横向零动量的差分)。横尾及 $F_{UU}(K't)\lesssim t$ 的证明只用距 $U$ 支撑至少 $K t$ 时的反射范数。两个读数均在格点上平方可积，可逐次用转移矩阵的正性。故因 $A_s/A_t\to1$，两个单极势系数相同。对实部与虚部分别应用，按 $z$ 的定义相加，得到
$$
          \langle U\bar z_{\sqrt{g_t}v_s}\rangle=D+o(1).
$$
具体地，$s$ 处的单极势除以 $V(0,x)$ 对 $x/s$ 在任一固定环带内一致，故能用此处的任意 $v_s$。这证明 (1)。
