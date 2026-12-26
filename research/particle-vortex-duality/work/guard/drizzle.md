# 次幂柱曲率下的正场磁流白噪声

**研究推导，待复核。** 临界三维最近邻自由 XY，仍按[盒和单位](chord.md)取 $h=H_s$。假定
$$
                 \mathcal T_s=s^{o(1)},\qquad X_s=s^{p+o(1)}
                                                                    \tag{1}
$$
于全部大尺度。固定任意 $\epsilon>0$，$L\ge s^{1+\epsilon}$，$s\to\infty$。则[长波压强 (2)](vapor.md)及其[末节的纵横磁窗](vapor.md#连同纵横磁窗)均成立。即使普通磁场没有全格距极限，也可用实际 $\rho(h)$ 和 $\chi=M(h)/h$ 作单位。普通边的光滑测试缩放为
$$
      A_i(x)=a F_i((x+e_i/2)/L),\qquad
                       a=(\rho(h)L^3)^{-1/2}.
$$
在每个复参数紧集上，
$$
   E_h e^{A\cdot I}=\exp\left(\frac12\int F\cdot F\right)+o(1).
$$
$F$ 可取有限张固定紧支光滑测试的任意复线性组合。以下只证明净流项，磁窗在文末说明。使用单条路径上的代数线积分，按直径截断，可以超过[按步数截断](vapor.md#一条开闭路的长度)中 $\chi$ 对 $L$ 的限制。

## 本尺度的三个参数

在 (1) 下，[穿越的多项式费用 (3)](cost.md#两个应用)给 $m=m_T(h)=s^{-1+o(1)}$。[磁状态方程 (3)](../../../ising-to-o-n/work/lee/equation.md#两个方向的比较)给 $hM=s^{-3+o(1)}$。并且
$$
                          \rho(h)=s^{-1+o(1)} .                     \tag{2}
$$
上界由 $\rho\le ChM/m^2$ 即得。下界取 $u=m/2$，由[化学势临界下界](../../../ising-to-o-n/work/lee/series.md#化学势压强与横向质量)及[正场屏蔽 (3)](../../../ising-to-o-n/work/lee/stiffness.md#正场刚度)有
$$
      c u^3/\log^2(2/u)\le g_{\beta_\chi}(u)
                          \le C u^2\rho(h) .
$$
三份估计对 $H_s$ 的任何固定紧正倍数范围均一致，因磁化、质量及刚度皆有相应的两侧场强比较。

## 分块压强保留内部正场

沿用[分块常数场 (2)](../../../ising-to-o-n/work/dimer-color/diagram/cube.md#一个分块常数场)，允许每个内点有非负纵场不超过 $C H_s$。对 $w\ge s$，取实普通边表 $U$ 支在边长 $C w$ 的格盒，$|U|\le u,\ |\nabla U|\le C u/w$，$u s\le C$。有
$$
             \boxed{\qquad
     \log E_h e^{U\cdot I}\le s^{o(1)}(w/s)^3(u s)^2 .
                   \qquad}                                        \tag{3}
$$
上界一致于包含支撑的有限自由盒，余下各节可在有限盒作估计再取自由极限。$s^{o(1)}$ 只随 $s$ 和固定常数变化。

说明所引分块证明的修改。先在边长 $l\le s$ 的每个立方块上把壁点锁为零角。对块内常数向量 $v$，$|v|l\le C$，令 $\phi(x)=v\cdot x$。梯度移到壁端及磁标签，按[多标签的纯虚端角](../../../ising-to-o-n/work/lee/screen.md#任意源的不等式)，壁端之间的压强上界之和仍至多
$$
      C |v|^2l^2\left(1+\sum_{d\le l,\ d\text{ 为二幂}}\mathcal T_d\right).
$$
确实纵场只降低这些壁端对的横向核。至少一端在内场的项再付
$$
        C |v|^2l^2\sum_{i\ \text{内部}}h_i m_i ,
$$
由 $\phi$ 的振幅和 Ward 即得，$m_i$ 是钉壁和内部场并存时的第一轴均值。距最近壁为 $d$ 至 $2d$ 的二进层上，$m_i\le C\sqrt{B(s)} a_d+C H_s X_s$，$B(s)=1+\max_{j\le C's}\mathcal T_j$，用[完整体积的一臂](../../../ising-to-o-n/work/os/vector/twist.md#同样的柱体给出完整体积的一臂估计)及内场磁化率上界。小距离按一处理。因此
$$
 \sum_{i\ \text{内部}}h_i m_i
       \le C+C\sqrt{B(s)}
            \sum_{d\le s,\ d\text{ 为二幂}}
                              \sqrt{\frac{s X_d}{d X_s}}
       \le s^{o(1)}.
$$
末步可用 Cauchy 和[线测试代价](chord.md#只按盒和使用) $L_s=s^{o(1)}$。因 $B(s)=s^{o(1)}$，每块的总代价至多 $s^{o(1)}|v|^2 l^2$。对于跨块或同壁边，逐边按 $\beta_\chi(\cosh |v|-1)$ 支付，仍有该界。

再由 $l_0$ 为不大于 $s$ 的最大二幂开始，在嵌套分割中取常数近似。首级取 $|v|\le C u$，其余级 $l$ 取相邻两级之差，$|v_l|\le C u l/w$。每级至多 $C(w/l)^3$ 个有贡献的块，用与 $\sqrt{l/s}$ 成比例的 Hölder 权，逐级代入即得 (3)。对不整齐的自由盒可先在外面补齐普通边，测试照样按完整盒延拓，缺少场可置零。

## 按单路的直径

只对固定实 $F$ 作估计。令
$$
       J=L/s,\qquad w=\lceil\sqrt{sL}\rceil ,
$$
故 $J\ge s^\epsilon$。用 $\int d\omega$ 表示对全部内部闭路及连接两磁端的开路求和再取均值。开路可等权指定两个方向。以 $D$ 记含全部测试支撑、边长 $C_F L$ 的格盒。则
$$
       \limsup_{\Lambda\uparrow\mathbb Z^3}
          \int\mathbf1_{\{\gamma\cap D\ne\varnothing,\
                               \operatorname{diam}\gamma\ge w\}}
                  \,d\omega\le C_F L^3\chi e^{-cmw} .              \tag{4}
$$
直径取最大范数。

为证 (4)，有限图上一条由 $y$ 到 $v$ 的横色开路，若要求先触及指定点 $z$，其首次到达 $z$ 的前缀积分至多为 $C K_h^\Lambda(y,z)$。这里前缀权用[带削弱记录的递推 (2)](../../../ising-to-o-n/work/large-charge/absorption.md#保留削弱历史的概率转移)的各步 $L$ 相乘，抵达时尚未读这次标记。确实首次到达有 $p_z=1$，直接停在显式 $z$ 腿的系数为 $\tfrac12\int_0^1 Z_{p'}/Z_p\,du\ge c$，用单点总邻强和 $h\le1$ 即得。对这批前缀改用原来的终点 $v$，余程是计入端点振幅的剩余横色核，至多为一。若对终点按 $h$ 求和，则是剩余图磁化，也至多为一。

对触盒的闭路，切开所触的普通边，如[开闭路长度估计 (6)](vapor.md#一条开闭路的长度)。所得开路必须至少到达一个距切口起点 $w/2$ 以上的点，用上面的前缀界求和。对从磁端 $y$ 出发的开路，强度按终点再求和时是 $h^2$ 乘相应的横色路测度再对两走向平均。当 $y$ 距 $D$ 不超过 $w$ 时同样求和，起点数至多 $C_F L^3$。其余起点必须碰到 $D$，故改为先对 $z\in D$ 再对距 $z$ 至少 $w$ 的 $y$ 求和。三项均只用 $O_F(L^3)$ 个根的横色核尾。送体积时固定 $s,L$，[带场步数界](../../../ising-to-o-n/work/large-charge/absorption.md#结论)使这些求和一致可截。全格再用[正谱的几何尾 (5)](../../../ising-to-o-n/work/large-charge/length.md#两个长度的预备比较)，得 (4)。

## 压强与方差的差

对所有实 $U$ 用[单路公式 (4)](vapor.md#一条开闭路的长度)。其所用的逐路正因子还给
$$
       \int(\cosh U_\gamma-1)d\omega
                         \le E_h e^{U\cdot I}-1 .                  \tag{5}
$$
取 $U=2A$，由 (3) 右端至多 $e^{s^{o(1)}}$。因此 $\cosh A_\gamma-1$ 在 (4) 的长路部分积分趋零，使用 Cauchy 和 $(\cosh x-1)^2\le\cosh(2x)-1$。确实 $mw=s^{o(1)}\sqrt J$，其增长快过任一固定的 $s^{o(1)}+\log L$，因为 $J\ge s^\epsilon$。这些路对单路方差也可忽略。

将所有触盒而直径小于 $w$ 的路依某一访问点所属的 $w$ 格块归类。每块 $Q$ 在其三倍盒旁取光滑切口，令 $A_Q$ 在该类路能使用的所有边上等于 $A$，支在边长 $C w$ 内且差分至多 $C_F a/w$。取 $t=\sqrt J$，则 $t a s=s^{o(1)}/J$，由 (3)
$$
         \log E_h e^{t A_Q\cdot I}
                    \le s^{o(1)}t^2(w/L)^3=o(1) .
$$
对该类的单路 Taylor 余项，用 $t\ge1$ 时
$$
      0\le\cosh x-1-x^2/2\le t^{-4}(\cosh(tx)-1).
$$
由 (5) 对每块付 $s^{o(1)}t^{-2}(w/L)^3$。求和后为 $o(1)$。于是送全格后
$$
        \log E_h e^{A\cdot I}
                     =\tfrac12 E_h(A\cdot I)^2+o(1).               \tag{6}
$$
这里只在单路强度中限制直径。分块时各盒配分不要求在原律下独立。

## 短路上的近似常量

对每条有向开路，起终点为 $y,v$，以
$$
                    b_\gamma=a F(y/L)\cdot(v-y)
$$
代替 $A_\gamma$，闭路取 $b_\gamma=0$。在短路上有
$$
              \int_{\operatorname{diam}<w}
                            |A_\gamma-b_\gamma|^2\,d\omega=o(1).
$$
确实取闭路上的任意一点，开路则取起点 $y$，按该点所在格块 $Q$ 分组，只涉及 $O_F((L/w)^3)$ 块。若此处给开路指定了方向，流积分按同一方向计算。用 $q_Q$ 记格块中心，将
$A-a F(q_Q/L)$ 乘前述切口。振幅至多 $C_F a w/L$，差分至多 $C_F a/L$。按 (3)、双定向二次下界及单路方差公式，其逐路平方积分至多 $s^{o(1)}(w/L)^5$。常量 $a F(q_Q/L)$ 的积分对闭路为零，对开路为该常量乘位移。开路端点由全格横色核计费，故用 $F(y/L)$ 代替 $F(q_Q/L)$ 的误差平方积分在全体格块上至多
$$
                C_F (w/L)^2 a^2 L^3 h^2\sum_z |z|^2 K_h(0,z)
                                  \le C_F' (w/L)^2.
$$
可先在各有限图作此估计，最后一个上界在固定 $h,L$ 送全格后使用。

在长路中，$b_\gamma^2$ 的积分也趋零。对两端满足 $|v-y|_\infty\ge w$ 的，直接用横色核的几何尾和 $F(y/L)$ 的支撑。对其余的，$|b_\gamma|\le C_F a w$，应用 (4) 即可。因此由单路强度及立方对称，
$$
 \begin{aligned}
     \int b_\gamma^2\,d\omega
       &=\frac{a^2 h^2}2\sum_{y,z}
                            K_h(0,z) [F(y/L)\cdot z]^2\\
       &=L^{-3}\sum_y |F(y/L)|^2\longrightarrow\int |F|^2 .
 \end{aligned}
$$
这里 $1/2$ 是把每条开路分到两种有向表后的系数。由平方范数的三角不等式可改回 $A_\gamma$，再用 (6) 得实参数结论。对每个固定实紧集上述常数可以统一，复紧集由取模和正规族得到。

最后，这个证明也允许在固定紧支上 $F$ 随 $s$ 变化并在 $C^1$ 中收敛，允许齐次场乘任意趋一因子。按[连同磁窗的论证](vapor.md#连同纵横磁窗)用 $\xi\le1/m$、$hM=s^{-3+o(1)}$，仍有 $\xi/L\to0$ 及 $L^3 hM\to\infty$。上述小剂量变化和测试变化正好允许其夹逼与移角，因此得到所称混合压强。
