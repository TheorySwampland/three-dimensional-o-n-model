# 检验事件漏掉任一远处小片

**条件推导，待复核。** 取[漏半面时的重抽](omit.md)的三维最近邻 XY、$\beta_\chi$、W、U、自由真面、格距 $1/n$ 及自由超滤。这里用[全尺度带权压强上界 (2)](../cofinal/bound.md)接[细管和完整外部 (2)](../action/line.md#结论)，并用[补远端 (6)](../hitting/support.md#对固定真盒的预测补读任意远端的费用)在端点的读法。后者也见[贯入方孔的端缝 (2)](../hitting/end.md#两份近似分别留下一端)。

## 任意小的开矩形

在时间零整面 $\Pi$ 上取两只固定方片 $X,Y$ 和一只有界开矩形 $W_0$，三者互相正离。与[原分区](omit.md#分区及结论)相同，$Y\subset Q_{R/2}$，$X,W_0$ 在 $Q_{3R}$ 外，$R\asymp n$，取整留有余量。$W_0$ 的物理边长可任意小。记
$$
   Z=\Pi\setminus(X\cup Y\cup W_0),\qquad L=Z\cup W_0 .
$$
各真角记为小写。要求[原分区的投影正则性](omit.md#以磁函数逼近一个密度)。现涉及的无界区域都是有限个有正间隔的有界矩形的补集，按[面角条件投影](../hitting/support.md#无界外区与磁投影)可同时缩入三个孔，避开至多可数个参数。令
$$
 \begin{aligned}
   p_n&=p_n(dx\,dy\,dz\,dw),\\
   q_n&=p_n(dz\,dw)\,p_n(dx\mid z,w)\,p_n(dy\mid z,w),\\
   r_n&=p_n(dz)\,p_n(dx\mid z)\,p_n(dy\mid z).
 \end{aligned}
$$
则对任意只读 $x,y,z$ 的事件列，
$$
    \boxed{\qquad
        p_n(E_n)\longrightarrow_{\mathscr U}0
              \quad\Longrightarrow\quad q_n(E_n)\longrightarrow_{\mathscr U}0 .
            \qquad}                                               \tag{1}
$$
重抽时给出 $w$，检验事件不使用 $w$。要在同一对方片上允许任意远处的开集，可先列举外部有理矩形，在各矩形内各取一个更小的孔随两方片同步内缩。限制在固定小参数段上，给第 $j$ 只小孔的内缩速度取足够小的正数，保留几何余量。逐个去掉相应例外参数即可，这时任一外部开集内均有可用的 $W_0$。以下只用明列的联合正则性。

## 在开矩形内逐个制备

沿用[压缩及真空](omit.md#漏半面上的真空分离)的 $b,\Omega,\mathcal K_{\rm f}$。令 $\mathcal V$ 为所有如下向量的闭线性包
$$
     A_1(t_1,x_1)\cdots A_m(t_m,x_m)\Omega,\qquad
     A_i(t,x)=U(t,x)A_i U(t,x)^* .
$$
这里 $A_i$ 是物理有界矩形上算子列的压缩，空间平移 $x_i$ 把其矩形放在 $W_0$ 的严格内部，实时间 $t_i$ 充分小，使该因子同 $W_0$ 外的压缩对易。该时间区间由[短时间对易 (1)](../modular/duality.md#全部有限能量)保证。只要每只支撑矩形分别可经一组开平移放入 $W_0$，就有
$$
                         A_1\cdots A_m\Omega\in\mathcal V.          \tag{2}
$$
各次移动后可互相重叠。在定义向量中可为每只矩形各取一组小的开平移，令这些平移后的矩形都落在 $W_0$ 内某只固定矩形中，从而实时间各有一个固定小区间。

事实上用 $\xi\perp\mathcal V$ 作测试，记 $a_i=(t_i,x_i), a_0=0$，有
$$
 \left\langle \xi,\,
     U(a_1)A_1 U(a_2-a_1)A_2\cdots U(a_m-a_{m-1})A_m\Omega
 \right\rangle=0
$$
在一组非空开参数内成立。作增量变量后仍含开集的直积。逐个变量使用[正能及谱锥](../modular/reset.md#真空生成的部分)，先在固定空间平移时延拓到正虚时间，再在固定正虚时间作空间解析延拓，最后回到任意实时间。每次其余因子都固定为有界算子。故全部增量为零时亦为零，得 (2)。

因此[真空分离 (3)、(4)](omit.md#漏半面上的真空分离)在 $\mathcal V$ 上仍成立。对 (3)，两算子之差杀掉真空，并同定义 $\mathcal V$ 所用的每个因子对易。对 (4)，正收缩在真空上的范数趋零，移过有限个有界因子后仍趋零，再用收缩性。这里并未证明 $\mathcal V$ 等于全部局域物理空间。

## 方片内的网格

固定小的 $\delta>0$，令 $a=X_\delta,\ B=Y_\delta$，分别从每边向内收 $\delta$。将 $B$ 均分为固定有限个小方片，各片边长严格小于 $W_0$ 的短边。取所有**内部**网格线的宽 $w_*>0$ 邻域在 $B$ 中的并 $S$，留下的分离小矩形记为 $B_i$。取 $w_*$ 充分小。记
$$
      b'=\bigcup_i B_i,\qquad D=\Pi\setminus(a\cup B),\qquad
          d=D\cup S=\Pi\setminus(a\cup b').
$$
以下角记录也用区域本身表示。对任意一致有界的 $u_n(x,z)$，有
$$
 \lim_{w_*\downarrow0}\lim_{\mathscr U}
       \| E_p[u_n\mid d]-E_p[u_n\mid D]\|_1=0 .
                                                                    \tag{3}
$$
这一步不需要 $u_n$ 为磁函数。

取小的固定 $\eta>0$，再取 $w_*<\eta/10$。将 $S$ 在所有内部网格线的端点和交叉点周围半径 $\eta$ 的方片内的部分记为 $S_0$，余下记为 $S_1$。先估计由 $D,S_1$ 再给 $S_0$ 的差。每次增加一个端点或交叉点附近的部分，设 $J$ 是此前已给记录。差的一阶范数可用差的符号 $F$ 检验。$F$ 只读 $J$ 及半径 $O(\eta)$ 的小方片；$u_n$ 只读 $J$ 及远处的 $a$。于是
$$
 \begin{aligned}
  \|E_p[u_n\mid J,S_{0,i}]-E_p[u_n\mid J]\|_1
      &= E_p\big[u_n(E_p[F\mid J,a]-E_p[F\mid J])\big]\\
      &\le \|u_n\|_\infty\,
           \|E_p[F\mid J,a]-E_p[F\mid J]\|_1 .
 \end{aligned}
$$
先取实函数，复数分开做。$J$ 的轴向长方体数有固定上界，故由[远端增益 (6)](../hitting/support.md#对固定真盒的预测补读任意远端的费用)，固定 $0<\epsilon<\Delta$，右端的超滤极限为 $O(\eta^{\Delta-\epsilon})$，常数不依赖 $\eta,w_*$。在此估计中 $a$ 同小方片有固定正距。

余下 $S_1$ 是固定有限条宽 $O(w_*)$ 的线段窗，彼此及与 $D\cup a$ 的距离均有只依赖于 $\eta$ 和已定几何的正下界。对每条可取一对固定嵌套矩形，内矩形装下该窗，外矩形仍不碰其余各窗及 $D\cup a$。由[细管和完整外部 (2)](../action/line.md#结论)作角测量后，每条窗与其余各窗、$D\cup a$ 的联合记录之间的互信息随 $w_*\downarrow0$ 趋零，先取超滤。按链式相加有 $I_p(S_1:D,a)\to0$，亦即上盖了 $I_p(S_1:a\mid D)$。由 Pinsker，$E_p[u_n\mid D,S_1]$ 与 $E_p[u_n\mid D]$ 之差在一阶趋零。再令 $\eta\downarrow0$，得 (3)。每次取嵌套矩形都在固定 $\eta$ 之后。

## 重抽全部小片

置
$$
            q^{\delta,w_*}=p(dd)\,p(da\mid d)\,p(db'\mid d).
$$
这里 $p(db'\mid d)$ 同时重抽全部小片，允许任意相依。为了得到[两次局部重抽 (5)](omit.md#两次局部重抽)的参考测度，另在 $a$ 及各 $B_i$ 外侧各取一圈固定正宽缓冲，严格留在对应 $X,Y$ 内。所有带缓冲矩形仍互相正离，各小片带缓冲后仍分别可平移入 $W_0$ 的严格内部。取 $T_a$ 及 $T_i$ 为各片只给自己缓冲时的条件密度平方根投影，$T_{b'}=\prod_i T_i$。后者是在给定 $d$ 后投到各片参考密度平方根张量积的秩一投影。写 $m_i$ 为各片的参考条件密度，则
$$
 E_p D\left(p(db'\mid a,d)\,\middle\|\,\prod_i m_i\,dB_i\right)
       \le\sum_i I_p(B_i:\Pi\setminus(B_i\cup Z_i)\mid Z_i)
       \le C_{\delta,w_*},
$$
其中 $Z_i$ 是本片缓冲，$dB_i$ 是该片角的 Haar 概率。第一步对 $i$ 用链式，第二步用[缓冲圈的真端信息 (3)](../hitting/support.md#在未读区选一个量子投影)。给定 $d$ 的版本由凸性得同一上界。因此对
$\omega^{\delta,w_*}(H)=\langle T_a\Omega,H T_{b'}\Omega\rangle$，按[原熵计算 (5)](omit.md#两次局部重抽)仍有
$$
              D(q^{\delta,w_*}\|\omega^{\delta,w_*})\le C_{\delta,w_*}.
$$
同时 $b(T_{b'})=\prod_i b(T_i)$，逐片用[同层乘法 (1)](../modular/duality.md#全部有限能量)。按 (2)，$b(T_{b'})\Omega\in\mathcal V$，故[原矩阵元 (6)–(7)](omit.md#两次局部重抽)仍成立，用到真空分离的输入仅此一枚。$T_a$ 无需移入 $W_0$。

## 送回原片

原来的[有限磁乘积逼近 (2)](omit.md#以磁函数逼近一个密度)不变，因为 $X\cup W_0$ 仍在大盒外。以 $X\setminus a,Y\setminus b'$ 作两端保留部分，[共同熵界 (8)](omit.md#送回两只原片)逐字适用，常数对 $\delta,w_*$ 一致。最后对逼近中的每份有界磁乘积 $u(x,z)v(y,z)$，
$$
      E_{q^{\delta,w_*}}[uv]=E_p\big[E_p[u\mid d]\,v\big].
$$
在 $v$ 上不必删去位于 $Y$ 内的网格。由 (3) 可在超滤后先送 $w_*\downarrow0$，再由投影正则性送 $\delta\downarrow0$，右端趋于 $E_p[E_p[u\mid L]v]$ 的超滤极限，即 $q_n$ 的相应极限。对共同熵界下的一阶 Cauchy 列按[原来的截断](omit.md#送回两只原片)交换这个迭代极限和逼近精度，得 (1)。

本页没有给出对 $W_0$ 的短边趋零一致的反向绝对连续模。因而不能在 (1) 中直接删去漏读的条件。
