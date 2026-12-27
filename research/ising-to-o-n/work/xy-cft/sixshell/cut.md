# 双切环中内洞密度的高尾读出最低非磁能量

**原格至固定场的研究推导，待复核。** 为[向内切口权 (2)](history.md#仍按真实律作条件平均)核算最多能从高尾获得何种幂。取三维最近邻临界自由 XY 的一份不动磁聚点 $P$，按[完整物理空间](../cofinal/intrinsic.md)使用给出它的一列格长 $N$ 和固定自由超滤。无需 W。固定整数 $K$，物理长度单位有 $N$ 格。$S_t$ 记半宽 $\lfloor tN\rfloor$ 的原格立方壁，$p$ 为全格真律。

## 结论

令 $B_N$ 为删去 $Q_N$ 全部穿界边的归一因子，$E_p B_N=1$。记
$$
      v_{1,K}=E_p[B_N\mid S_K],\qquad
      \pi_K=\text{半宽 }4KN\text{ 的完整自由盒律},\qquad
      u_K=\frac{d(\pi_K)_{S_K}}{dp_{S_K}} .
$$
定义
$$
        \mathcal E(K)=\lim_{M\to\infty}\lim_{\mathscr U}
                  E_{\pi_K}[v_{1,K}\mathbf1_{\{v_{1,K}>M\}}] .
$$
两道互离删边的配分比给上界 $E_{\pi_K}v_{1,K}\le C$，故该量存在。先把 $K$ 固定，尾阈值 $M$ 也在每次送格距时固定。写
$$
            d=\inf_{\chi\ne1}d_\chi,\qquad\inf\varnothing=\infty ,
$$
这里取出现的全部[非磁物理荷的底能](../fixed/cone.md#径向热步与单重底层)，不是内部转角的非零电荷。若 $d<\infty$，则对充分大的 $K$ 有
$$
                \boxed{\qquad
                     c_P K^{-d}\le\mathcal E(K)\le C_P K^{-d}.
                       \qquad}                                    \tag{1}
$$
若 $d=\infty$，对每个 $A<\infty$ 有 $\mathcal E(K)\le C_{P,A}K^{-A}$。故要在这份格距实现上把该尾本身提高到任意幂，恰须全部物理空间等于磁空间。下界在每个 $K\ge 4$ 也有，必要时减小常数。特别，某一固定的 $K$ 已有零尾也足以排除全部非磁荷。

这里使用四倍完整盒下的高尾。相同内删权在**全格真边缘**的高尾已有[反向绝对连续](../armmotion/outer.md)，两者不能交换。结论给[双切环](../armmotion/annulus.md)中一个指定比值的限制，没有给[任意历史乘积](height.md)的下界。

## 同一枚内删权激活每份非磁正底

固定任一非磁荷 $\chi$，底能 $h=d_\chi$。按[真壁两端 (2)–(3)](../pairball/wall.md#两端)在中心作非负点制备 $Z_\varepsilon$，对面用位置 $Le_3$ 的伴随点乘 $L^{2h}$，记后者为 $Y$。置
$$
      F_t=t^h E_p[Z_\varepsilon\mid S_t],\qquad
      G_K=K^{-h}E_p[Y\mid S_K].
$$
以下极限先按 $\mathscr U$，再送制备宽度趋零、$L\to\infty$，需要时仍用超滤。给定任一 $K\ge4$，有
$$
 \begin{gathered}
           0\le F_2\le C_\chi v_{1,2},\qquad
           0\le G_K\le C_\chi u_K,\\
                \lim E_p G_K=0,\qquad
                  \lim E_p[F_2G_K]=(2/K)^h .
 \end{gathered}                                                     \tag{2}
$$
上界指逐格本质上界的迭代上极限，常数可增大固定倍。$v_{1,2}$ 正是所引真壁在半径二处的内切口。于是先按 $S_2$ 再按 $S_K$ 分隔，得
$$
        \liminf E_p[v_{1,K}G_K]\ge C_\chi^{-1}(2/K)^h .
$$
在 $v_{1,K}\le M$ 部分至多 $M E_pG_K$，对其余部分用 $G_K\le C_\chi u_K$。$M$ 固定，先完成迭代极限再放开 $M$，即得 $\mathcal E(K)\ge c_\chi K^{-h}$。由[物理热迹](../copy/purity.md#结论)，底能集合若非空则最小值取得，故有 (1) 的下界。

还有向量版。在固定大球半径 $\rho$，用[全部物理荷的径向展开 (2)](../pairball/radial.md#结论)表示内删权，取 $x=x_\rho(B_N)$。自由壁输入有共同上界，因为 $m_{2N}(B_N)=E_{\pi_2}v_{1,2}\le C$。可将 $B_N$ 换成 $v_{1,2}$，一切外侧足够远的整面向量不变。对 $C_\chi v_{1,2}-F_2\ge0$ 用[完整球面正锥](../pairball/shell.md#结论)，在所用迭代极限中即有
$$
                     x\ \ge\ c_\chi (2/\rho)^h v_{\bar\chi}.
                                                                    \tag{3}
$$
左槽的底向量记作 $v_{\bar\chi}$，其配对方向同[单荷分量](../pairball/mix.md#在任一子事件上只留同一物理荷)。可先在固定宽度送格距，利用保正制备的逐格上界，再以同一角正锥的闭性缩宽。特别每份出现的正底方向在同一枚内删权的向量里都有严格正系数，常数允许依荷而变。该式不要求原格壁变量有反演协变性。

## 在高尾之外扣去有限磁带

假定 $d<\infty$，取有限带内实磁场的有界模板 $U_N$，使 $x_\rho(U_N)$ 的全部不高于 $d$ 的磁分量和 $x$ 的相同。可用同一单位 $1/4$ 球内固定有界磁柱的有限线性组合。确实[低层磁模板的选择](../copy/filter.md#磁模板对一份球面带的近似)给相应有限维满秩，其整面反射向量在磁空间中，故完整径向展开亦然。系数只须在这份实现列的极限中选取，不依赖 $K$。令 $\mathcal I=\{\chi\ne1:d_\chi=d\}$，
$$
               a_\chi=\rho^d\langle v_{\bar\chi},x\rangle>0
                             \quad(\chi\in\mathcal I).
$$
每个该底层单重，其余谱距 $d$ 有正隙。存在 $\delta>0$，使
$$
   \lim E_{\pi_K}\left|
       v_{1,K}-E_p[U_N\mid S_K]
                      -K^{-d}\sum_{\chi\in\mathcal I}a_\chi F_{\chi,K}
                       \right|\le C K^{-d-\delta}.                 \tag{4}
$$
这里各 $F_{\chi,K}$ 用 (2) 的制备。给出从径向带回到四倍盒的理由。在内输入 $B_N-U_N$ 中再减 $\sum_\chi a_\chi Z_{\chi,\varepsilon}$。在半径 $\rho$ 处的所有 $d$ 以下及等于 $d$ 的分量均已消去，因每个点的球面向量为 $\rho^{-d}v_{\bar\chi}$。在固定内壁上的 $m$ 仍有上盖，按[非负点的自由预测](../fixed/bright.md#各个物理荷的真壁读数)即可。对第三坐标正侧镜面，镜距 $t\ge \rho$ 时，[完整展开](../pairball/radial.md#结论)给整面范数至多 $C t^{-d-\delta}$。镜距较小时从固定内壁起用[自由壁到镜面](../copy/slit.md#用单边正热隙)的共同粗界。对每个固定 $K$，可先在所需镜距的固定紧段上选最大值的收敛子列，半段正热隙给一致性，见[从完整带回到自由一阶 (4)](../extended/restriction.md#在远处一张壁上逼近正底标记之和)。于是[单镜至真壁 (11)](../screen/crossbox.md#任意幂的传递)取幂大于 $d+\delta$ 给 (4)。所有常数在固定 $K$ 以前取得。

由于 $\|E_p[U_N\mid S_K]\|_\infty$ 一致有界，且 $E_{\pi_K} F_{\chi,K}\le C_\chi$，(4) 即给上界。准确地，对 $A_M=\{v_{1,K}>M\}$，$\pi_K(A_M)\le C/M$，有界部分的高尾可以去掉。反之，每个 $F_{\chi,K}\to0$ 在 $\pi_K$ 下依概率成立。确实其 $p$ 下一阶趋零，再用[自由盒反向比较](../entropy/iterate.md)传到 $\pi_K$。在 $A_M^c$ 上，由 (4) 中的逐格三角不等式，令 $B=K^{-d}\sum_\chi a_\chi F_{\chi,K}$，则
$$
       E_{\pi_K}[B\mathbf1_{A_M^c}]
          \le E_{\pi_K}\min(B,M+\|U_N\|_\infty)
                     + E_{\pi_K}|v_{1,K}-E_p[U_N\mid S_K]-B| .
$$
右端首项先取固定 $M$ 即消失。因此还可对高尾本身保留主项，
$$
       \mathcal E(K)=K^{-d}
             \sum_{\chi\in\mathcal I}a_\chi
                            \lim E_{\pi_K}F_{\chi,K}+O(K^{-d-\delta}) .
$$
这里 $\lim E_{\pi_K}F_{\chi,K}$ 采用上述共同迭代极限，未将其当作不依赖 $K$ 的量。其正下界也可用 $G_K\le C_\chi u_K$ 和 $\lim E_p F_K G_K=1$ 取得。

没有额外物理荷时，对任意 $A$ 先令磁截止高于 $A$，只作 $U_N$ 的有限消元即可，用相同的高余项计算得到 $\mathcal E(K)\le C_A K^{-A}$。没有由此断言某个固定 $K$ 上高尾为零。
