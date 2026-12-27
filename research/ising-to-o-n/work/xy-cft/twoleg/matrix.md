# 同面两只量子方片的完整一荷项

**原格定理，研究推导待复核。** 三维最近邻零场自由 XY 在 $\beta_\chi$。使用[真切口](slit.md)、[背向删边的两壁算子](../operator/wall.md)、[模板零频 (6)](../report/wire.md#正交固定只计二荷)、[原格两阶接线](../aperture/kernel.md)和[真实一荷边界读数](../aperture/principal.md)。不要求 W。本页在**迹范数**中展开真空约化，连同片间纠缠的收缩也可直接测试。

## 结论

令 $\Pi$ 为任一整格坐标中面，$\mathcal H_i$ 为片 $D_i=(x_i+Q_{h_i})\cap\Pi$ 的 Haar 平方可积空间，$x_i\in\Pi,\ h_i\ge1$。写 $s=(s^1,s^2)$ 为实二维自旋，$G(x)=E[s_0\cdot s_x]$，
$$
            g_t=a_t^2=G(te_1),\qquad b_t^2=E\cos(2\theta_0-2\theta_{te_1}),
                    \qquad d_t=b_t/g_t .
$$
对每个片有只依赖该片的两个自伴迹类算子 $M_i^\alpha$，$\alpha=1,2$，满足
$$
   \operatorname{Tr} M_i^\alpha=0,\quad
   \|M_i^\alpha\|_1\asymp 1/a_{h_i},\quad
    \operatorname{Tr}(M_i^\alpha A)=m_\alpha(A)
                       \quad(A\text{ 反号奇}) .                      \tag{1}
$$
$m(A)$ 是[单端量子首荷 (1)](../surplus/leg.md#结论)的系数。反号指片内全部角同时加 $\pi$ 所诱导的共轭作用。反号偶的 $A$ 与 $M_i^\alpha$ 配对为零。下文另给片内公式。在 $\mathcal H_1\otimes\mathcal H_2$ 上记真空联合约化密度为 $\rho_{12}$，各片约化密度为 $\rho_i$。若 $D=|x_1-x_2|_\infty\ge C_0\max(h_1,h_2)$，则
$$
 \boxed{\begin{aligned}
   &\left\|\rho_{12}-\rho_1\otimes\rho_2
          -2G(x_1-x_2)\sum_{\alpha=1}^2 M_1^\alpha\otimes M_2^\alpha
                                                  \right\|_1\\
   &\hspace{25mm}\le
         C\frac{g_D}{a_{h_1}a_{h_2}}
                       \left(\frac{d_D}{d_{h_1}}+\frac{d_D}{d_{h_2}}\right).
 \end{aligned}}                                                       \tag{2}
$$
每个 $d_D/d_h\lesssim (h/D)^\eta$，某个固定 $\eta>0$。若把两片各自都投到反号奇部，右侧不变。两片都投到反号偶部，中心化后右侧可改成
$$
                 C\,\frac{g_D}{a_{h_1}a_{h_2}}
                     \sqrt{\frac{d_D d_D}{d_{h_1}d_{h_2}}}.
$$
片内任取子集可再作部分迹。若使用者只需两个收缩的配对，(2) 给出的主项为各自真空均值之积加上
$2G(x_1-x_2)m(A_1)\cdot m(A_2)$，这里 $m$ 作用于各自奇部。双线性约定不加共轭。

## 真壁上的迹类读数

先看半径 $h$、中心为原点的一片。对 $r\ge2h$，设 $S_r$ 为 $\partial Q_r$ 的真角，$p_r$ 为全格边缘。用 $\mathcal S_1$ 表片内迹类。定义 $\mathcal S_1$ 值的 $L_r$，使对于连续有限秩核 $A$，
$$
      \operatorname{Tr}(L_r A)
                             =E[Z_{D_h}(A)\mid S_r].
$$
具体地，取自由 $Q_{4r}$，给定整壁后内核相同。在[切口的振幅式](slit.md#结论)把 $\langle a_t,Aa_s\rangle$ 替换为 $|a_s\rangle\langle a_t|$，积掉未指定变量并除以壁密度即可。其迹范数至多在相同积分中使用 $\|a_s\|_2\|a_t\|_2$。因此[对角积分 (1)](slit.md#结论)直接给出
$$
      \operatorname{Tr}L_r=1,\qquad
         E^{\rm free}_{Q_{4r}}\|L_r\|_1\le C,\qquad
       E L_r=\rho_h,\qquad E[L_r\mid S_R]=L_R\quad(R>r).            \tag{3}
$$
首式用恒等算子消去切口。后两式用[整数插入](../energy/band.md#整数插入的欧氏块)及最近邻分隔，先对连续有限秩的矩阵元成立，再由一组可数的 Fourier 基矩阵元识别迹类算子。$L_r$ 一般既不正也不自伴。反射整个图的时间坐标时 $L_r$ 变成 $L_r^*$，共同改变内部自旋坐标时按对应酉作用共轭。反射等式由互换上下振幅直接可见。

下文用 $u_r,v_r$ 分别表示在 $4r,\lfloor r/2\rfloor$ 处删跨边后，$S_r$ 的边缘相对 $p_r$ 的密度。沿用[两种权 (1)](../operator/wall.md#两个删边权)，令
$$
    \mathcal W_r=L^2((u_r/v_r)dp_r),\quad
    \mathcal W_r^\vee=L^2((v_r/u_r)dp_r),\quad
        K_{rR}=\frac{dp_{r,R}}{dp_rdp_R},\quad
        T_{rR} f=E[f(S_r)\mid S_R] .
$$
对偶配对相对 $dp_r$。有
$$
    u_r,v_r\ge c,\qquad E u_r=E v_r=1,\qquad
    E u_r v_r\le C,\qquad K_{rR}\le C u_r v_R
                                             \quad(R\ge128r).     \tag{4}
$$
于是取 $r=256h$，由 $L_r=T_{2h,r}L_{2h}$ 及 (3) 得
$$
       \|L_r(x)\|_1\le C v_r(x)\int u_{2h}\|L_{2h}\|_1 dp_{2h}
                               \le C' v_r(x),\qquad
       \|L_r\|_{\mathcal W_r(\mathcal S_1)}\le C'' .               \tag{5}
$$
此处的向量值范数即把迹范数代入加权二阶范数。只对每个固定 $A$ 有标量上界不足以给出 (5)，这里先在一张壁上取迹范数，再用删边图平均。


## 加权空间上的首项与中性误差

令 $H_t=E[s_0\mid S_t]/a_t$，$B_t$ 为[真实一荷读数 (1)](../aperture/principal.md#两种真实预测)，均按实二维向量记。于是
$$
       \|B_t\|_\infty+\|H_t\|_\infty\le C,\qquad
       E[B_t^\alpha H_t^\beta]=\tfrac12\delta_{\alpha\beta}.
$$
$B_t/a_t$ 是对递增盒的鞅，$a_t H_t$ 是对递减外部的逆鞅。令 $R\ge C_1 r$，
$$
              w=a_R/a_r,\qquad v=d_R/d_r .
$$
以下的 Hilbert–Schmidt 范数均从 $\mathcal W_r$ 到 $\mathcal W_R$，对应的核在 $dp_r$ 下作用。用 $\mathcal P_{\rm o},\mathcal P_{\rm e}$ 表读数关于全部自旋同时反号的奇、偶投影，设 $\mathbf E_r f=\int f\,dp_r$ 输出一份常数。则
$$
 \boxed{\begin{aligned}
     \big\|T_{rR}\mathcal P_{\rm o}
                     -2w\sum_{\alpha=1}^2 H_R^\alpha
                             \langle B_r^\alpha,\cdot\rangle_{p_r}
                         \big\|_{\rm HS}
                              &\le C w v,\\
     \big\|T_{rR}\mathcal P_{\rm e}-\mathbf E_r\big\|_{\rm HS}
                              &\le C w\sqrt v .
 \end{aligned}}                                                       \tag{6}
$$

先证奇部。按[加权算子 (2)](../operator/wall.md#两个删边权)的实版本，奇部中第一色反号奇、第二色反号偶的分量在 $T_{rR}/w$ 下距离某个秩一算子至多 $C\tau_2/(w\tau_1)\lesssim v$，且本身 Hilbert–Schmidt 范数有界。这里 $\tau_1\asymp w,\ \tau_2\asymp w^2v$ 均由[两阶接线 (2)](../aperture/kernel.md#两阶接线)在实际尺度成立。第一色反号指所有自旋第一分量同时反号，另一色同理。两投影是相应权中的正交投影。

在该分量置 $V=T_{rR}/w,\ m=H_r^1,\ \ell f=2 E[B_R^1 f]$，则
$$
          Vm=H_R^1,\qquad \ell V f=2 E[B_r^1 f],
                         \qquad \ell V m=1 .
$$
$m,\ell$ 的相应加权范数由 (4) 有界。于是 $V-(Vm)\ell V$ 的 Hilbert–Schmidt 范数至多 $Cv$。确实把这个差写成 $(\ell Vm)V-(Vm)\ell V$，两处同时换成秩一近似后为零，逐处替换只付 $Cv$。第二色同理，复化即可得首行。这是[磁腿投影 (4)–(5)](../operator/wall.md#用实际的两枚磁腿作投影)换用 $B_t$ 后的形式。

再证偶部。按共同转角 Fourier 分解，所有非零偶荷的 Hilbert–Schmidt 范数之和至多 $C\tau_2$，由[逐荷上界 (2)](../operator/wall.md#两个删边权)及 $\tau_{j+1}\le\tau_1\tau_j,\ \tau_1\le1/4$ 即可。后一个门槛通过固定 $C_1$ 实现。写 $K_0$ 为 $K_{rR}$ 的共同转角零频。背向删去 $r/2$ 及 $4R$ 的跨边后，写两端新边缘相对原边缘的密度为 $f,g$。由[背向删边](../operator/wall.md#背向删边)，新联合律相对旧联合律的密度为 $v_r u_R/Z_0$，$c\le Z_0\le C$。故新边缘积上的零频及其还原因子为
$$
           K'_0=K_0/D_0,\qquad D_0=Z_0 f g/(v_r u_R).
$$
$D_0$ 为秩一核，且 $D_0\le C u_r v_R$。事实上由 (4) 先得
$f/v_r\le C u_r E[v_R u_R]\le C' u_r$，另一侧交换。同样 $K_0\le C u_r v_R$。两壁锁角后的谐波不变，故[模板零频 (6)](../report/wire.md#正交固定只计二荷)用于新图给
$$
       \int(\sqrt{K_0}-\sqrt{D_0})^2 v_r u_R\,dp_rdp_R
                                                     \le C\tau_2 .
$$
乘回平方根之和，利用两项的上界，
$$
    \int |K_0-D_0|^2\frac{v_r u_R}{u_r v_R}\,dp_rdp_R\le C\tau_2 .
$$
这正是零频距离秩一的加权 Hilbert–Schmidt 平方误差。仍用上一段的秩一替换，改为 $V$ 取零频转移，$m=1,\ \ell f=E f$，可将秩一项取为 $\mathbf E_r$。由 $\sqrt{\tau_2}\lesssim w\sqrt v$ 得 (6) 末行。

上述核差 $K$ 作用在迹类值函数上仍有
$$
   \left\|\int K(x,\cdot)L(x)\,dp_r(x)\right\|_{\mathcal W_R(\mathcal S_1)}
                       \le\|K\|_{\rm HS}\|L\|_{\mathcal W_r(\mathcal S_1)} .
$$
这只是先用三角不等式再对标量模长作加权 Cauchy。无需给迹类空间选 Hilbert 结构，单有标量算子范数界则不够。


## 一荷系数

定义
$$
             M^\alpha=a_r^{-1}E[B_r^\alpha L_r]\qquad (r\ge2h).
                                                                    \tag{7}
$$
对两个半径比较时，可先在较小壁把更外面的 $B_R^\alpha/a_R$ 投影到内盒。由鞅性及 (3) 得 (7) 与 $r$ 无关。$B_r$ 在时间反射下不变，此事也可在定义它的远点极限中将远点反射。故 $M^\alpha$ 自伴。由内部对称与 (3)，$M^\alpha$ 在片内同时反号下变号，且迹为零。取 $r=256h$，由 (4)、(5) 立得迹范数上界 $C/a_h$。

为见下界，取片内乘子
$$
                 F=|D_h|^{-1}\sum_{x\in D_h} s_x^\alpha .
$$
对角乘子可直接用普通函数作插入，因对两侧振幅的配对中间取乘法恰使上下输入相同。由 $B_r$ 的远点定义及固定平移下的二点比值，
$E[B_r^\alpha F]=a_r/2$。又 $E F^2\lesssim a_h^2$，只需按二维距离求和，使用 $g_t/g_h\lesssim (h/t)^{3/2}$，$1\le t\le h$。故 $E[|F|\mathbf1_{|F|>K a_h}]\lesssim a_h/K$。固定充分大 $K$，将 $F$ 在该事件上置零再除以 $K a_h$ 得收缩，其在 (7) 中给出 $c/a_h$ 下界。

识别[单端系数](../surplus/leg.md#结论)。取反号奇的有界 $A$，$y=-N e_3$ 在负时间，先固定片再令 $N\to\infty$。由[上下半空间的切口公式](../energy/band.md#整数插入的欧氏块)，
$$
     E[\eta_A s_y^\alpha]=E[\operatorname{Tr}(L_r A)\, s_y^\alpha] .
$$
这里 $\eta_A$ 是整面 $A\Omega$ 的波函数。左边只有负侧外测，右边将两侧积分投到整壁；两边先对有限秩核相等，再以 Fourier 投影强逼近，分别用波函数二阶收敛和 (3) 的迹范数可积性。将右边除以 $G(y)$，按[真实一荷边界读数 (1)](../aperture/principal.md#两种真实预测)得极限 $\operatorname{Tr}(M^\alpha A)$。固定 $h,r$ 时 $L_r$ 的迹范数有依赖 $r$ 的逐值上界，由有限图正连续密度即得。

在左边先将 $s_y^\alpha$ 换为它在 $y+Q_{\lfloor N/4\rfloor}$ 壁上的预测。这个替换也适用于 $s_0$ 与 $s_y^\alpha$ 的配对。预测的上确界至多 $Ca_N$，该壁在中心 $Q_{\lfloor N/2\rfloor}$ 以外。由[单端首荷 (2)](../surplus/leg.md#结论)，
$$
   \left|E[\eta_A s_y^\alpha]-m_\alpha(A)G(y)\right|
                \le C\|A\|\frac{a_N^2}{a_h}(h/N)^\kappa .
$$
故取极限得到 (1)。只有对已有系数的识别使用单端代理，(7) 自身的定义及下述迹范数展开均不依赖代理。

## 配对两份真壁

给每片使用自身中心。设 $R=\lfloor D/16\rfloor$，$C_0$ 足够大使 (6) 可从每个 $r_i=256h_i$ 用到 $R$。暂省下标，在外壁上写
$$
 \begin{aligned}
         L_R&=\rho_h+A_R+O_R+J_R,\qquad
             A_R=2a_R\sum_{\alpha=1}^2 H_R^\alpha M^\alpha,\\
      O_R&=\mathcal P_{\rm o}L_R-A_R,\qquad
      J_R=\mathcal P_{\rm e}L_R-\rho_h .
 \end{aligned}
$$
三个非常数项都具有零均值。由 (5)–(7) 和固定倍数比较，记 $w_h=a_D/a_h,\ v_h=d_D/d_h$，则
$$
 \begin{aligned}
    \|A_R\|_{\mathcal W_R(\mathcal S_1)}&\lesssim w_h,\\
    \|O_R\|_{\mathcal W_R(\mathcal S_1)}&\lesssim w_h v_h,\qquad
    \|J_R\|_{\mathcal W_R(\mathcal S_1)}\lesssim w_h\sqrt{v_h}.
 \end{aligned}                                                       \tag{8}
$$

由[两份同面整数插入](../energy/band.md#整数插入的欧氏块)及给定双壁后两个内核独立，迹类中有
$$
                   \rho_{12}=E[L_{R,1}\otimes L_{R,2}] .
$$
两份连续有限秩矩阵元已可识别该式。为控制其 Bochner 积分，把两片中心各自 $4R$ 处的跨边删去。两壁同时远离两组切口，故[删边比较 (9)](../../ising-ii/annulus/twist.md#任意记录与删边集合)给出原联合壁律相对两壁边缘积的密度至多 $C u_{R,1}u_{R,2}$。于是对任意两份迹类壁函数有
$$
       \|E[F_1\otimes F_2]\|_1
          \le C \prod_{i=1}^2\int u_{R,i}\|F_i\|_1\,dp_{R,i}
          \le C'\prod_{i=1}^2\|F_i\|_{\mathcal W_{R,i}(\mathcal S_1)} .
$$
末步用 (4)。展开两壁，奇偶相乘由整体反号消失。两份 $A_R$ 配对中，中心自旋的条件预测可同时还原为原自旋，给出
$$
 E[H_{R,1}^\alpha H_{R,2}^\beta]
             =\frac{\delta_{\alpha\beta}}{2a_R^2}G(x_1-x_2).
$$
其余奇部由 (8) 至多付 $Cw_{h_1}w_{h_2}(v_{h_1}+v_{h_2})$，偶部至多付 $Cw_{h_1}w_{h_2}\sqrt{v_{h_1}v_{h_2}}$。这证明 (2)。
