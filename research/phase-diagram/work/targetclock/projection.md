# 整层磁预测的矩与带复位移的两种估计

研究推导，待复核。沿用[两根磁腿](rectangle.md)中的零场态、$a_l=l^{-3}\sum_{Q_l}G$。取一枚实分量 $S=s^i$，以下估计也适用于两实分量的固定线性组合。对坐标整层和面对角整层，用[整层条件独立及反射](../../../ising-to-o-n/work/continuity/glue.md)取得平稳 Markov 表示。沿法向取一步格平移 $v$，坐标面时为 $e_i$，对角面时为 $e_i\pm e_j$。后者跨两个相邻间隙。所得转移 $P$ 是层概率上的正自伴收缩。令 $U_1,U_2$ 为层内平移，一起用 $v$ 和两条横向格基作坐标。对角时取 $e_i\mp e_j$ 和剩下的轴，生成指数二的子格。起始奇偶层任意。

## 格上估计

对实整步 $l\ge1$ 及固定 $2\le p<\infty$，
$$
                   \boxed{\|P^l S\|_p\le C_p\sqrt{a_l}.}             \tag{1}
$$
这里 $S$ 在其原层作为点变量。所需两个预备事实如下。

第一，联合谱中 $P=e^{-E},U_i=e^{\mathrm i k_i}$，$|k|_\infty\le C E$，允许 $E=\infty$。对于坐标层见[完整谱锥](../erosion/cone.md)。说明其粗式如何传给对角层。给层上任一有界局部读数 $W$，在方向 $v$ 的反射 Hilbert 空间取 $W$ 的谱。对横向一步 $u$ 和 $m\le c t$ 有
$$
   \int e^{-tE}|2\sin(k_u/2)|^{2m}\,d\nu_W
             \le C\|W\|_\infty^2(Cm/t)^{2m}
$$
当 $t$ 充分大。左边是 $\langle\bar W\,\tau_{tv}(2-\tau_u-\tau_{-u})^m W\rangle$。沿 $v$ 的一个非零坐标取轴向时间，两组支撑间有 $t-O_W(1)$ 的空带。在轴向谱中一次格差乘子至多 $C E' e^{C E'}$，$E'$ 为该轴能量，用的是坐标层的谱锥。预留 $2m$ 步后取上确界即得上式。按[锥的取幂论证](../../../ising-to-o-n/work/ward/flux/cone.md#联合谱的下界)，在 $|2\sin(k_u/2)|\ge b$ 上取 $m=\lfloor c' b t\rfloor$ 后送 $t\to\infty$，得 $E\ge c'' b$。仅需对层上局部变量稠密取极限。

第二，对任意边长 $d$ 的格基盒 $B$，以及实系数 $|c_w|\le d^{-3}$，有
$$
               \left\|\sum_{w\in B} c_w S_w\right\|_p
                     \le C\sqrt p\sqrt{a_d},\qquad p\ge2 .           \tag{2}
$$
先在有限偶周期上取偶矩。系数取绝对值只会增大右方所需的偶矩上界，因单色矩逐项非负。对非负表用[实方向半平面无零点](../../../ising-to-o-n/work/continuity/cone-source.md#实铁磁图)，单变量配分是偶的指数型整函数，非零根在虚轴，故其除以零处值后为 $\prod_j(1+t^2/y_j^2)$，其中 $y_j$ 为正虚根的虚部。缺场点可先加正权再取极限。用 $1+x\le e^x$，实指数矩至多为以自身方差为参数的高斯上界。取体极限后方差至多 $C a_d$，因为盒内每行只用 $C d$ 内的核，[磁谱的盒和估计](rectangle.md#可分离时)给 $a_{Cd}\lesssim a_d$。大于 $p$ 的最近偶整数也给 (2)。

为证 (1)，取 $p>2$。$P^lS$ 是距层 $l$ 步的磁腿对该层的条件期望。把这根腿在格基的三维盒 $[0,d)^3$ 上平均，记算子为 $B_d$。置
$$
            A_d=I-(I-B_d)^m,\qquad d=1,2,4,\ldots,d_0\asymp_m l,
$$
其中 $m$ 是充分大的固定整数，$m d_0\le l/4$，小 $l$ 可直接用有界性。把 $I=A_1$ 写成 $A_{d_0}$ 加 $A_d-A_{2d}$ 之和。各项的条件期望在 $L^{2p}$ 中至多 $C_{p,m}\sqrt{a_d}$，用 (2) 及条件 Jensen 即可。对每个差，二范数至多
$$
                       C_m (d/l)^m\sqrt{a_l}.
$$
确实，三维平移对应 $P^j U_1^b U_2^c$，$I-B_d$ 的谱乘子模至多 $C d E$。用一半空带付出 $l^{-m}$，另一半的二范数平方为常数乘距离 $\asymp l$ 的磁二点，至多 $C a_l$。以 $L^2$ 和 $L^{2p}$ 插值到 $L^p$，利用 $a_d\le(l/d)^3 a_l$，$m$ 足够大时可按二幂求和。末项 $A_{d_0}$ 单独用 (2)，即得 (1)。

## 第一轴的复横移

取坐标轴作时间，$n$ 为平行于层的坐标单位向量或面对角单位向量。令 $\chi$ 是横向动量原点附近光滑截断，等于一的范围固定，支撑充分小。则当 $|\operatorname{Im}z|\le0.99 l$ 时，有
$$
       \left\|\chi(k)e^{\mathrm i z n\cdot k} P^l S\right\|_{p_0}
                     \le C\sqrt{a_l},\qquad
          \frac1{p_0}=\frac12-\frac1{1024}.                       \tag{3}
$$
在实格位移上，去掉 $\chi$ 的差在同一范数中至多 $C e^{-c l}\sqrt{a_l}$。在实轴，乘子 $\chi(k)e^{\mathrm i z n\cdot k}$ 的 Fourier 系数绝对和一致有界，先减去最近的整数位移后逐次分部即可。因此用 (1) 得实轴四范数界。虚部模等于 $0.998l$ 时在截断支撑上由[小能量谱锥](../erosion/cone.md#回到任意转移向量)有 $|k|\le1.001 E$，仍有固定比例实转移，二范数至多 $C\sqrt{a_l}$。用三线插值即得 (3)，下条带一样。实格点的截断误差用二范数的指数小量和四范数界插值。谱乘子均作用于层上向量，需用全纯性时，任一固定 $l$ 在竖向有界的子条带内可直接用 $\chi$ 的光滑 Fourier 级数。

## 固定实间隙内的复时间

取上述任意层方向。令 $0<\eta<1$，$\operatorname{Re}z\ge\eta R$，$|z|\le C_0 R$，$R\ge1/\eta$。存在层上向量的分解
$$
    P^z S=Y+Y',\qquad
    \|Y\|_{p_1}\le C\eta^{-C}\sqrt{a_R},\qquad
    \|Y'\|_2\le C\eta^{-C} R^{-4}\sqrt{a_R},
                \qquad p_1=2+c\eta .                               \tag{4}
$$
更具体地可以先随意保留不超过 $\eta R/4$ 的整步差平移，再用同一估计。若 $Y$ 按下述方式保留统一实转移 $\lfloor\eta R/4\rfloor$，且 $\eta R$ 充分大，则对 $1\le d\le\eta R/100$，对格基中至多固定数 $m$ 个模至多 $d$ 的整步向量作乘积差，
$$
              \|\Delta_1\cdots\Delta_m Y\|_2
                   \le C_m\eta^{-C_m}(d/R)^m\sqrt{a_R}.            \tag{5}
$$
差按平移输入点来取，包括时间方向。用 (5) 时要求总位移不超过 $\eta R/16$。

说明构造及常数。取 $l=\lfloor\eta R/4\rfloor$，将 $P^z S$ 写成 $P^{z-l}P^l S$。按[复时间展开 (4)](rectangle.md#复时间的矩)，
$$
           P^{z-l}=B_{z-l}+\mathcal R,\qquad
        \|B_{z-l}\|_{p_1\to p_1}+\|B_{z-l}\|_{2\to2}
           + R^4\|\mathcal R\|_{2\to2}\le C\eta^{-C}.
$$
这里的多项式依赖可直接读出。对 $H=I-P$ 的 Poisson 半群 $e^{-wH}$，在正实轴四范数收缩、虚轴二范数收缩，按角度插值到离虚轴至少 $c_0\eta$ 的扇区得 $2+c\eta$ 范数界。用半径 $c_1\eta |z-l|$ 的圆取固定阶导数，每阶至多付 $C/(\eta |z-l|)$。按 $1-P$ 展开至余项阶四，所有误差只用 $|z-l|\lesssim R$ 和 $\operatorname{Re}(z-l)\gtrsim\eta R$，故至多付 $\eta$ 的固定负幂。将主项作用于 $P^l S$ 定义 $Y$，用 (1) 及 $a_l\lesssim\eta^{-3}a_R$ 即得 (4)。移动时保持 $B_{z-l},\mathcal R$ 固定，仅在 $P^l S$ 上平移。由前述谱锥和预留实转移，得到 (5) 及所有平移后的 (4)。这不需要分数步转移的保正性。
