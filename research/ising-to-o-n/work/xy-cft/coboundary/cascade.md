# 多尺度簇符号与单层磁化密度

**研究推导，待复核。** 使用[锐角锥内的正磁窗](cone.md)，结论适用于三维零场自由 XY 的 $\beta_\chi$，不取柱曲率、有序阈值或单臂假设。改进小球幂，并在部分尺度上得到原格单层复磁化的密度上界。

## 结论

用 $n=3$ 表体窗，$n=2$ 表坐标平面单层窗，$D_L$ 为立方 $Q_L$ 或与该平面的交，面经过原点。分别置
$$
       B_L^2=\mathbb E\left(\sum_{x\in D_L}s_x^1\right)^2,
       \qquad Z_L(f)=B_L^{-1}\sum_x\overline{f(x/L)} z_x ,
$$
其中求和限于相应体或面。基窗 $f$ 支撑及上界固定，非零取值落在一只张角严格小于 $\pi/2$ 的闭锥里，且在一个固定开立方或面方块内 $|f|\ge c>0$。可另取任意有界紧支双窗 $g$，无符号或方向要求。

在所有格距都能取 $q=1$。若有更强的下列历史界，可取 $1<q<3/2$，
$$
               \frac{B_L^2}{B_\ell^2}
                   \le C(L/\ell)^{2n-q}\qquad(1\le\ell\le L).        \tag{1}
$$
常数只须在所用的末端尺度 $L$ 上统一。对任意固定 $k\ge0$，
$$
   \boxed{\quad
     \sup_b\mathbb E\big[(1+|Z_L(g)|^k)
                 \mathbf1_{\{|Z_L(f)-b|\le t\}}\big]
                 \le C t^{2\beta},\qquad
             0<\beta<\min(1,q/(n-q)),\quad 0<t\le1 .
         \quad}                                                     \tag{2}
$$
因此**全格距**可用任意小于一的体窗幂、任意小于二的面窗幂。对 $q>1$，体窗可用严格大于一的幂，普通绝对磁化有两阶导数。单层还有下列加强。若 $n=2$ 且 $q>1$，则对某个 $\eta>0$，
$$
   \boxed{\quad
      \int_{\mathbb R^2} (1+|\xi|)^\eta
          \left|\mathbb E\left[P e^{\mathrm i \xi\cdot Z_L(f)}\right]\right|
               d\xi \le C_P .\quad}                                 \tag{3}
$$
这里 $P$ 是任意固定个同单位有界紧支面磁窗实虚部的固定多项式，含 $P=1$。点积识别 $\mathbb C=\mathbb R^2$。故面窗有一致有界的 Hölder 密度，带上述多项式权也成立。没有证明处处正的下界或给定所有远资料后的同一结论。

由[体面方差计数](../screen/cluster.md#磁量单位)，
$$
       B_L^2\asymp
         \begin{cases}
          L^3 X_L,& n=3,\\
          L^2 A_L,& n=2,
         \end{cases}
      \qquad A_L=\sum_{j\le L,\ j\text{ 为二幂}} X_j/j .
$$
[滑动红外](../../infrared/scale.md#结论与临界点)给 $q=1$。若
$$
          X_L/X_\ell\le C(L/\ell)^{3-q_0}
                 \qquad(1\le\ell\le L),\qquad 1<q_0<3/2,             \tag{4}
$$
则体可取 $q=q_0$，面可取 $q=(1+q_0)/2$。确实在 $\ell<j\le L$ 写 $u=j/\ell,m=L/\ell$，由 $X_j\le X_L$ 及滑动红外，
$$
              X_j/j\lesssim (X_\ell/\ell)\min(u,m^{3-q_0}/u).
$$
二进求和给 $A_L/A_\ell\lesssim m^{(3-q_0)/2}$。由[严格上幂](../../large-charge/magneticpower.md)，对某个 $q_0>1$，(4) 在二进下标中有正下密度。取 $\log_2 X_{2^j}-(3-q_0)j$ 的历次向下纪录，其净下降至少线性，单步降幅有界。向下取整补中间半径只付常数。故 (3) 的原格单层结论已适用于一族正下密度尺度，以面自己的方差为单位。

## 每个频带的两种可能

取[小盒平方量](cone.md#小盒平方量)的 $n$ 维版本。每组 $h=1,2$ 各有条件独立公平符号，$Z_L(f)=\sum_{i\in I_1\cup I_2} a_i\sigma_i$，$A_i=|a_i|$。小盒数 $N=m^n$，边长 $\ell\asymp L/m$，$Y_j$ 是第 $j$ 盒的第 $h$ 色总和乘 $L^n/(\ell^n B_L)$。记 $t_{ij}$ 为其中第 $i$ 簇的非负系数，$S_k=N^{-1}\sum_{ij}t_{ij}^k$，$W=\sum_i A_i^2$。有
$$
 \begin{aligned}
     V=\mathbb E Y_j^2&\asymp m^{2n} B_\ell^2/B_L^2\gtrsim m^q,\\
     \Pr(S_2<V/2)&\lesssim m^{-2}\log(2m),\\
     \|W\|_p+V^{-2}\|S_4\|_p&\le C_p .
 \end{aligned}                                                       \tag{5}
$$
体版已证，面版仍有指标距离 $u$ 的两小盒协方差至多 $CV/(1+u)$。事实上点界给 $C X_\ell/((1+u)\ell^3)$，而 $B_\ell^2/\ell^4\gtrsim X_\ell/\ell^3$。故二次配对求和至多多一个对数。这里可依次在全部所用盒上取同一张有限点的振幅及连通分区表。

固定
$$
       0<\alpha<\alpha'<q/(n-q),\qquad
            \lambda=\alpha'(n-q)/q<1,\qquad w=t^\lambda .
$$
当 $n=2,q>1$ 时允许 $\alpha>1$。置 $K=\lceil t^{-2\alpha}\rceil$，$m=\lceil t^{-2\alpha'/q}\rceil$。频带下限取
$$
         t_0=L^{-(n-q)/2-\delta}
$$
且 $\delta>0$ 固定充分小，使 $t_0^{-2\alpha'/q}=o(L)$，故 $t_0\le t\le1$ 时能放下所需盒。逐色有如下两者至少其一成立，例外概率为 $O(t^{p_0})$，可取某个 $p_0>2\alpha$。

1. 至少 $K$ 枚簇满足 $A_i>\kappa t$。
2. $\sum_{i:A_i\le\kappa t}A_i^2\ge c w^2$。

这里 $\kappa>0$ 是绝对小常数。事实上若第一种不成立，由[大小簇分解](cone.md#大小簇的确定性分解)得
$$
          S_2\le C(K W S_4)^{1/3}
                       +C N\sum_{i:A_i\le\kappa t}A_i^2 .
$$
$V/N\gtrsim m^{q-n}\gtrsim w^2$。第一项超过 $V/4$ 的概率由 (5) 至多为 $C_p(K/V)^p\lesssim_p t^{2p(\alpha'-\alpha)}$。再加上 (5) 的第二行，因 $4\alpha'/q>2\alpha$，即得所述例外幂。

## 有任意相位的 Fourier 积分

给定分区与振幅，记
$$
 \begin{aligned}
  F_h(t;c)&=\sup_{e,u}\ t\int_{-1/t}^{1/t}
           \exp\!\left[-c\sum_{i\in I_h}
                           \sin^2(u_i+s\,a_i\cdot e)\right]ds,\\
  F(t;c)&=\sup_u\ t^2\int_{[-1/t,1/t]^2}
           \exp\!\left[-c\sum_i \sin^2(u_i+a_i\cdot v)\right]dv .
 \end{aligned}
$$
$c>0$ 任取，$u$ 为任意实相位表。第一式的 $e$ 为单位方向，须对本组所有向量有 $|a_i\cdot e|\ge c_*A_i$，其中 $c_*$ 由锥角固定足够小。因此另一组任意非零向量的垂线都可用。求上确界只为处理积分区域的平移。

先设 $\alpha<1$。一维遇第一种可能时，只保留其中 $K$ 枚，用凸性把乘积上盖为单枚指数中常数变为 $cK$ 的均值。每一项在该区间按周期分段，$|a_i\cdot e|/t\ge c_*\kappa$，故 $F_h\lesssim_c K^{-1/2}\lesssim t^\alpha$。若为第二种，写 $E(s)=\sum_{i\in I_h}\sin^2(u_i+s a_i\cdot e)$，任取一个区间内最小点 $s_0$。由
$$
         4 E(s)\ge\sum_{i:A_i\le\kappa t}
                  \sin^2((s-s_0)a_i\cdot e)
                          \gtrsim w^2|s-s_0|^2 ,
$$
剥去指数的一半作高斯上盖，按长 $1/w$ 分段，余下的一半由 $F_h(w;c/2)$ 控制。故
$$
          \mathbb E F_h(t;c)\le C_c t^\alpha+
                             C_c(t/w)\mathbb E F_h(w;c/2).
$$
这里例外事件已付掉。迭代有限次，最后的平凡项幂为 $1-\lambda^j$，$j$ 足够大时超过 $\alpha$，其余项的幂为 $1-(1-\alpha)\lambda^k\ge\alpha$。因此
$$
                         \mathbb E F_h(t;c)\lesssim_c t^\alpha .     \tag{6}
$$

二维若任一组有第一种情形，仍抽一枚大簇。在它的单位方向上积分单枚的因子，其垂线积分用另一组的 $F_{3-h}(t;c)$，即使有任意相位亦可用。方形在这两个坐标中只需常数个区间覆盖。于是
$$
                         F(t;c)\le C_c t^\alpha F_{3-h}(t;c).
$$
这一步允许另一组的簇方向各不相同。若两组都在第二种情形，则两组小向量的矩阵和满足
$$
               \sum_{i:A_i\le\kappa t} a_i a_i^{\mathsf T}
                                       \ \ge\ c' w^2 I .
$$
因两组跨组方向间的正弦绝对值有正下界，分别按平方长为权抽取一个方向，即得该式。取相位代价在方形上的最小点 $v_0$，同前得到 $E(v)\gtrsim w^2|v-v_0|^2$，此处 $E$ 取两组之和。于是
$$
           \mathbb E F(t;c)\le C_c t^{2\alpha}
                              +C_c (t/w)^2\mathbb E F(w;c/2).
$$
再次作有限次迭代，得 $\mathbb E F(t;c)\lesssim_c t^{2\alpha}$。用公平符号的特征函数上界和[小球的 Fourier 上盖](cone.md#两组横截符号)，即得 $t\ge t_0$ 时 (2) 的无权版。常数倍的区间变化可用有限个平移覆盖，不需另向下延伸频带。

## 更小的半径

在基窗下界区域内选两批合起来互不相邻的点，各有 $\asymp L^n$ 枚。给定其余自旋，记 $M$ 为 $Z_L(f)$ 的条件均值，置 $s=L^{n/2}/B_L$，有 $s\gtrsim L^{-(n-q)/2}\ge t_0$。按[单格密度上界](cone.md#单格尺度以下)，每批贡献的二维条件密度至多 $C/s^2$，两批各自中心化后的尾概率在 $s$ 单位下有任意阶幂上界。故对 $t<t_0$，
$$
      \Pr(|Z_L(f)-b|\le t\mid\text{其余自旋})
             \le C_p(t/s)^2(1+|M-b|/s)^{-p}.
$$
当 $|M-b|\ge 2s$ 时，取至少一批中心化波动超过 $|M-b|/4$，用另一批的密度上界即可。由条件二次矩，至少有一半条件概率落在 $M$ 的 $Cs$ 邻域，故
$$
 \mathbb E(1+|M-b|/s)^{-p}
       \lesssim \mathbb E(1+|Z_L(f)-b|/s)^{-p}
       \lesssim s^{2\alpha}
$$
取 $p>2$，最后一步用已得半径 $s$ 以上的界。由 $t\le s$ 和 $\alpha<1$ 得 $O(t^{2\alpha})$。任取 $\beta<\alpha$，用 $g$ 的一致高矩和 Hölder 即得 (2)。

## 单层的可积特征函数

现在 $n=2,q>1$，固定 $1<\alpha<\alpha'<q/(2-q)$，同时取充分近一的 $\beta<1$ 使 $\alpha+\beta>2$。在频带 $1/(2t)\le|v|\le1/t$ 上放零相位，仍用以上两种可能。任一组有第一种时，大簇抽样和 (6) 给归一积分 $O(t^{\alpha+\beta})$，其中 (6) 的指数另取 $\beta$，可用同一 $\alpha'$ 和 $t_0$。两组都在第二种时，小向量直接给指数上盖 $e^{-c(w/t)^2}$，因为零相位的最小点就是零。例外概率为 $O(t^{p_0})$，$p_0>2\alpha$。故存在 $\zeta>0$ 使
$$
        \mathbb E\int_{1/(2t)\le|v|\le1/t}
                e^{-c\sum_i\sin^2(a_i\cdot v)}dv
                         \le C_c t^\zeta\qquad(t_0\le t\le1).         \tag{7}
$$

对 $P$ 为次数 $k$ 的多项式，把给定分区和振幅后的 $P$ 按公平独立符号展开，其 Walsh 级数只用次数至多 $k$。Cauchy 给条件特征函数的绝对值上界
$$
        \big(\mathbb E[|P|^2\mid\mathcal A]\big)^{1/2}
          \Pr\Big(\sum_i J_i\le k\Big)^{1/2}
          \le C_k\big(\mathbb E[|P|^2\mid\mathcal A]\big)^{1/2}
                    e^{-c\sum_i\sin^2(a_i\cdot v)} .
$$
这里 $J_i$ 独立且 $\Pr(J_i=1)=\sin^2(a_i\cdot v)$，因特征函数的 Walsh 系数模方恰是这组 Bernoulli 权。最后以 $\exp(-\sum J_i)$ 作 Markov 上盖。第一因子有任意固定阶一致矩。对带内**归一**积分取 Hölder，(7) 只损任意小的幂。故频带求和给 (3) 到 $1/t_0$，可取 $\eta>0$ 足够小。

在 $|v|>1/t_0$ 展开原格 $P$，绝对系数和仅有 $L$ 的固定多项式增长。每个单项式涉及至多 $k$ 个点，先扣除这些点，再用互不相邻的 $\asymp L^2$ 点。在 $|v|\le c B_L$ 内得到 $e^{-c' s^2|v|^2}$，而 $s/t_0\gtrsim L^\delta$。在更高频段用[单点高频估计](../screen/density.md#高频端)，固定足够多点给可积衰减，其余给指数小量。两段皆可吸收多项式代价，完成 (3)。

## 体窗的二阶导数

当 $n=3,q>1$ 时，取 $1<2\beta<2q/(3-q)$。写 $M_L(f)=\mathbb E|\operatorname{Re}Z_L(f)|$，记 $Z=Z_L(f)$，$U=Z_L(g),V=Z_L(h)$。由 (2) 得
$$
       D^2 M_L(f)[g,h]=
           \frac2\pi\mathbb E\left[
             \frac{U\cdot V}{|Z|}
                   -\frac{(U\cdot Z)(V\cdot Z)}{|Z|^3}\right] .       \tag{8}
$$
一致线性化的理由如下。设 $p(z)=z/|z|$，零点取零。当 $|z|\le t$ 时，用 $2+t|u|/|z|$ 控制 $p(z+tu)-p(z)-tDp(z)u$，当 $|z|>t$ 时用 $Ct^2|u|^2/|z|^2$，后一界在 $t|u|>|z|/2$ 时也成立。在两区分别二进分段，以 (2) 吸收 $|U|,|V|$ 的固定幂，得梯度线性化余量 $O(t^{2\beta})$。同理沿直线积分给绝对矩本身的二次展开和 $O(t^{1+2\beta})$ 余量。对任意极限律，(8) 的连续窗读数由 (2) 截掉零点后直接传递。

若 (1) 只在每个固定倍率的极限中以同一常数成立，也可对连续场取得 (2)，$n=2,q>1$ 时取得 (3)。在任意固定正 $t$ 或固定频带先让 $L$ 趋于无穷，所用有限步迭代只有有限个固定倍率，无需单格段。特别，已有幂二点 $|x|^{-q}$ 且 $1<q<3/2$ 的体磁场可用 (8)。面迹可先由连续场作法向平滑，固定切向盒的方差、协方差及振幅界在先令格距趋零再去平滑后成立。具体取厚度 $a$ 的非负概率核，把每个面窗换成乘此核的体窗，分区法仍用 $m^2$ 个切向盒，所用各盒取同一法向核。每个小盒真方差在极限后可比 $m^q$，指标距离 $u$ 的协方差至多 $C m^q(1+u)^{-q}$。故 (5) 的常数对每一批固定尺度在依次取极限时保留。以 Fatou 过 (7) 的固定带，再求和，连续面迹也有 (3)。
