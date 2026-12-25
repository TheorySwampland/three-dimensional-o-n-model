# 只守恒相邻两点的一份带噪平方也会冻结

**研究推导，待复核。** [热浴投影的提升](../cascade/layerfreeze.md#协方差的提升)不必要求完整的振幅表被保存。可以每条边同时重抽两点的全部自旋，只固定两点一根轴的平方和。甚至可先在每个格点给该平方加独立的高斯误差，再将新读数的两点和守恒。高斯误差的标准差可随格距极限趋于无穷。

## 设定和例子

用[一阶磁导数](torque.md#一份随机实窗)的三维最近邻、固定有限 $N\ge3$、周期磁化率端点、W 及纯牛顿平台的可积二荷纪录。取两个固定正交实轴，记
$$
        X_i=\sqrt2\,s_i^X,\qquad q_i=(s_i^Z)^2,\qquad
        M(v)=\frac1{R^3\sqrt{g_R}}\sum_i v(i/R)X_i,\qquad
        m_R=R^3 b_R,\quad Y_R=R^3 b_R^2 .
$$
先送偶周期图热力学体积再送格距极限，记合并的上极限为 $\limsup_R$。有 $Y_R\to\infty$ 和 $R^3g_R\to\infty$，由[可积纪录](../polar/moment.md)和[普通增长 (1)](../twoplane/regular.md#结论)分别取小于 $3/2$ 和小于三的指数即可。

给每点增加独立的标准高斯 $G_i$，与原图独立。取
$$
              r_i=q_i+\tau_R G_i,\qquad \tau_R^2=o(Y_R) .
$$
以下初态均为上述乘积平衡律。对任意固定 $C>0$ 和光滑紧支实窗 $v$，有
$$
 \boxed{\quad
        \limsup_R\mathbb E\left|M(v;C R^2)-M(v;0)\right|^2=0 .
       \quad}                                                       \tag{1}
$$
后面的时间参数表示在相应时刻的自旋上计算同一个磁窗。适用的动态包括下面两种。

* 每条边独立以速率一作条件热浴。在边 $ij$ 更新时固定外部全部变量及 $r_i+r_j$，重抽两点自旋与两点噪声。可以取 $\tau_R=0$。
* 每点速率一固定 $r_i$ 和外部，重抽本点自旋与噪声。另每边速率一保持所有自旋不动，给定 $G_i+G_j$ 后只重抽 $G_i-G_j$。当 $\tau_R>0$ 时，第一种更新的本点自旋密度在通常条件律上只多一个因子
  $$
                   \exp\big(-(r_i-q_i)^2/(2\tau_R^2)\big).
  $$
  第二种更新直接用独立的方差二的高斯重抽差。

因而不要求每个点的任何一个真实分量绝对值保持不变。第二例在 $\tau_R\to\infty$ 时，单次点更新的自旋律与通常点热浴在平衡平均下的总变差趋零。确实 $q_i\in[0,1]$，附加因子的对数振幅至多 $(|r_i|+1)/\tau_R^2$，依概率趋零。这一单步估计未作 $R^2$ 时间上的累积比较。

## 一般的局部条件更新

在有限图上用编号 $e$ 表一批条件热浴。$B_e$ 为其更新集，直径及每点所涉编号数有固定上界。每步固定外部、再固定 $B_e$ 上任意一组本地读数，按平衡律条件重抽 $B_e$，以速率一进行。$P_e$ 为相应的条件期望，$D_e=I-P_e$，$\mathcal L=\sum_e D_e$，$P_t=e^{-t\mathcal L}$。若两组更新集互不相交且无边相接，则 $D_e,D_{e'}$ 交换，由同时给定共同外部后两组的条件独立性即可。

设同一平衡样本在第 $e$ 种更新前后给出 $r_i,r_i'$，只要求
$$
          \left\|\sum_{i\in B_e}(r_i'-r_i)\right\|_4
                       \le\eta_R,\qquad
               \frac{R^2\eta_R^2}{Y_R}\longrightarrow0 .            \tag{2}
$$
上面两个例子均有 $\eta_R=0$。下文证明 (2) 蕴含 (1)。不要求过程不可约，也不要求更新保持递增函数。

用 $r_i$ 代替 $q_i$ 构造[一阶磁导数](torque.md#一份随机实窗)里的 $D_R,W_{R,n}$，即
$$
     W(x)=\frac1{\alpha m_R}\sum_i(r_i-1/N)\kappa_n(x-i/R),
        \qquad
     \kappa_n=\frac1{cn}\sum_{k=1}^n 2^{-k}\partial_1\eta_{2^{-k}} .
$$
常数 $\alpha,c$ 及平滑核沿用该页，$n$ 固定后 $\kappa_n$ 是确定的光滑紧支函数。令
$$
                w=vW-\partial_1 v .
$$
取光滑紧支实函数 $a$ 在 $v$ 的支撑邻域等于第一坐标。则
$$
        \lim_{n\to\infty}\limsup_R
          \left(\|M(w)\|_2+\|M(aw)-M(v)\|_2\right)=0 .                \tag{3}
$$
事实上对于任意固定的光滑紧支 $g$，噪声贡献给 $M(g W)$ 的二阶矩为
$$
           \frac{\tau_R^2}{\alpha^2 m_R^2}\sum_i
                      \|M(g\kappa_n(\cdot-i/R))\|_2^2
                                        \le C_n\tau_R^2/Y_R ,
$$
使用了噪声独立性、磁窗二点的一致上界和只有 $O_n(R^3)$ 个非零项。故原来的导数公式不变。同时 $\sup_x\|W(x)\|_4\le C_n$ 于所需紧集和充分大的图，由[真二荷矩](../polar/uniform.md)与高斯项的四阶矩得到。

## 乘法的交换误差

每个更新集内选一处位置 $i_e$，置 $a_e=a(i_e/R)$，用足够大周期图使 $a$ 在周期缝邻域为零。对 $a$ 或 $a^2$，相邻更新编号的取值差至多 $C/R$。对 $M(w)$ 需要下面的代替式，
$$
 \boxed{\quad
    \sum_e\|D_e M((a-a_e)w)\|_2^2
                 \le C_n\left(\frac1{R^5 g_R}
                         +\frac{1+\tau_R^2}{R^2Y_R}
                         +\frac{\eta_R^2}{Y_R}\right)=o(R^{-2}) .
       \quad}                                                       \tag{4}
$$
对 $M(v)$ 及 $a^2$ 同样成立，且只需第一项。

为证 (4)，把投影平方写成更新前后差的二阶矩的一半。先只改 $X$ 不改 $W$。这时只有 $B_e$ 内点改变，付 $|a-a_e|\le C/R$ 及 $|X_i'-X_i|\le 2\sqrt2$，每步平方至多 $C_n/(R^8g_R)$。再用新自旋把 $W$ 改成新值。此时
$$
 \begin{aligned}
       \alpha m_R(W'(x)-W(x))
           &=\sum_{i\in B_e}(r_i'-r_i)
             [\kappa_n(x-i/R)-\kappa_n(x-i_e/R)]\\
           &\quad+\kappa_n(x-i_e/R)\sum_{i\in B_e}(r_i'-r_i).
 \end{aligned}
$$
方括号所给的窗在乘 $(a-a_e)v$ 后，其磁读数四阶范数至多 $C_n/R$，因窗高为 $O_n(1/R)$，可用非负固定光滑大窗及普通磁高矩控制。这里的 $a-a_e$ 在远处只用有界性。各个 $r_i'-r_i$ 的四阶范数至多 $C(1+\tau_R)$，第二行总量用 (2)。于是每步的这一部分平方至多
$$
             \frac{C_n}{m_R^2}
                     \left(\frac{1+\tau_R^2}{R^2}+\eta_R^2\right).
$$
以上各项只需对固定比例大盒内的 $O_n(R^3)$ 个编号求和，得到 (4)。

## 时间积分

令 $F=M(v)$、$T=C R^2$，定义
$$
           U=\int_0^T P_t F\,dt,\qquad H=\sum_e a_e D_e U .
$$
由谱定理，
$$
    \mathcal L U=(I-P_T)F,\qquad
    \sum_e\|D_e U\|_2^2\le T\|F\|_2^2,\qquad
    \sum_e\|D_e P_T F\|_2^2\le T^{-1}\|F\|_2^2 .
$$
因 $D_e$ 为正交投影，(4) 和 Cauchy 给
$$
       \langle H,M(w)\rangle
                      =\langle (I-P_T)F,M(aw)\rangle+o(1)
                                                                    \tag{5}
$$
于每个固定 $n$。误差正是对 $e$ 求和的 $\langle D_e U,D_e M((a_e-a)w)\rangle$。

仿照[热浴投影的估计](../cascade/layerfreeze.md#协方差的提升)，有
$$
   \|H\|_2^2=\sum_e a_e^2\langle D_e U,F-P_T F\rangle
                  -\sum_{e<e'}(a_e-a_{e'})^2\langle D_e U,D_{e'}U\rangle.
$$
末项只须上控相邻编号，因其余投影交换，内积非负。相邻项用平方和，连同系数至多 $C' T\|F\|_2^2/R^2$。首和中的 $P_T F$ 由前述两个谱界和 Cauchy 支付。首和中 $F$ 的一份再用 (5) 的证明，将 $a,w$ 换成 $a^2,v$，得到
$\langle(I-P_T)F,M(a^2 v)\rangle+o(1)$。
故 $\limsup_R\|H\|_2$ 有与 $n$ 无关的有限上界。

最后先在 (5) 取格距极限，再按 (3) 送 $n$ 到无穷。左边趋零，右边与 $\langle F,(I-P_T)F\rangle$ 之差也趋零。后者为所求平衡均方改变量的一半，得到 (1)。
