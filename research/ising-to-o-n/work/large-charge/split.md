# 镜像两份自由方柱给出一荷能量的严格尺度差

考虑三维最近邻零场 XY，取 $\beta=\beta_\chi$ 及自由侧壁。记 $B_r=[-4r,4r]^2$，写 $m_r=E_1(r)$。存在只依赖模型的 $c,C>0$，对每个整数 $r\ge1$ 成立
$$
 \boxed{\qquad m_r-m_{3r}\ge c(2r)^{-C} .\qquad}                       \tag{1}
$$
这里尺度差是绝对量，下界可远小于 $m_r$。对第一处曲率特别有用，因为当 $E_2-2E_1$ 很小时，两个连续的荷增量都与 $m_R$ 很接近。

## 从一点走到最近的壁

在 $\mathbb Z\times B_r$ 记自由柱点积为 $G$，时间零层上的两个点简记为 $x,y$。写
$$
 a_x=\langle\psi_1,z_x\psi_0\rangle,\qquad z_x=e^{i\omega_x}.
$$
各首向量按[落点估计](landing.md)选取单位归一化、非负 Fourier 系数。由[首达估计 (5)](passage.md)，$\sum_x a_x^2\ge c$。也可用两个扇区 $1,0$ 的单差线在中层必有一个落点直接得到。取 $a_x$ 最大的点，则 $a_x\ge c/r$。由[零荷三角不等式](../infrared/charged.md)，对任意 $w$ 有
$$
 a_w\ge G(w,x)a_x .
$$
事实上取第三点 $(n,x)$，将两边同乘 $e^{n m_r}$，在固定 $r$ 的无限长柱取 $n\to\infty$ 两端首投影，除以 $a_x$ 即可。

选择 $w$ 为 $x$ 到最近一面侧壁的垂足，设 $d=|w-x|$。则
$$
 G(w,x)\ge c(2r)^{-C},\qquad a_w\ge c(2r)^{-C}.                         \tag{2}
$$
若 $d<16$，只需单边下界和三角不等式。若 $d\ge16$，取 $s=\lfloor d/8\rfloor$。垂直于线段 $[w,x]$ 的另一横向坐标距两壁至少 $d$。所以以 $w$ 为起点朝 $x$ 走 $s$ 步可直接使用[自由面估计 (1)](face.md)，这一段的点积至少为 $c s^{-4}$。余下线段上的点距所有侧壁都至少 $s$，总长度至多 $16s$，分成常数个长 $2j$（$1\le j\le s$）的步和至多一次单步。每一步两端均可放下 $Q_j$，相接面上用临界盒判据及镜像选取同一优良点，给点积下界 $c j^{-4}$，见[落点估计的临界几何](landing.md)。三角不等式相乘便得 (2)。此处可以选择触及哪一面壁。即便 $x$ 很靠近角点也不需要把它送到一个预先指定的远处壁点。

## 在最近的壁上连接镜像副本

把两份方柱按上述壁排列为镜像，在每层只接通对应点 $w,w'$ 之间一条边，强度 $\epsilon\in[0,\beta_\chi]$。记其传递算子为
$$
 K(\epsilon)=e^{\epsilon V/2}(K\otimes K)e^{\epsilon V/2},
 \qquad V=\cos(\omega_w-\omega_{w'}).
$$
两份横截面以镜像识别。写 $\Lambda_j(\epsilon)$ 为总荷 $j$ 的扇区范数，$\lambda_j$ 为原单柱的扇区范数。有
$$
 \Lambda_0(0)=\lambda_0^2,\qquad
 \Lambda_1(\epsilon)\ge\lambda_1\lambda_0(1+\epsilon a_w^2/2).
                                                                            \tag{3}
$$
对后者取总荷一的单位向量
$\Phi=(\psi_1\otimes\psi_0+\psi_0\otimes\psi_1)/\sqrt2$。
它是未连接算子的本征向量，本征值 $\lambda_1\lambda_0$。$V$ 在 Fourier 基下矩阵元非负，$K\otimes K$ 与 $\Phi$ 也有相同非负性。故 Rayleigh 商中指数乘子的级数只保留常数及一次项给下界，
$$
 \langle\Phi,K(\epsilon)\Phi\rangle
 \ge\lambda_1\lambda_0(1+\epsilon\langle\Phi,V\Phi\rangle).
$$
对角期望为零，两个交叉矩阵元均为 $a_w^2/2$，所以 $\langle\Phi,V\Phi\rangle=a_w^2/2$。这里无需对简并本征值使用微扰展开。

中性增长满足
$$
 0\le \log\frac{\Lambda_0(\epsilon)}{\lambda_0^2}
       \le C\epsilon^2(1+1/m_r).                                         \tag{4}
$$
确实，对有限长的两份端面也自由的柱求导，配分函数的对数导数为每层连接边的点积之和，端面按半权。任意一层 $(t,w)$ 至 $(t,w')$ 的点积，在连接强度 $\eta\le\epsilon$ 时由[带参数 Simon 估计 (6)](../sector/fold.md)取第一份柱的指示函数得到上界
$$
 \frac{\eta}{2}\sum_l
 G\big((t,w),(l,w)\big)\,\cdot 1
 \le \frac{\eta}{2}\sum_{k\in\mathbb Z} e^{-|k|m_r}
 \le C\eta(1+1/m_r).
$$
第一因子已按 Ginibre 增边到**未接通的单份无限柱**，其时间衰减用一荷扇区范数及乘相位的酉性。第二因子只用点积至多一。积分、除以长度，固定 $r,\epsilon$ 使长度趋于无穷，两个自由端角积分均为零荷首态提供非零系数，得到 (4)。估计不需中性扇区内的谱隙。

## 严格增益

取 $\epsilon=c_0 a_w^2/(1+1/m_r)$，$c_0>0$ 足够小。由 (3)、(4) 以及 $\log(1+u)\ge u/2$（$0\le u\le1$），
$$
 m_r-\log\frac{\Lambda_0(\epsilon)}{\Lambda_1(\epsilon)}
 \ge \frac{c\,a_w^4}{1+1/m_r} .
$$
连接后的矩形横截面为 $2(8r+1)$ 乘 $8r+1$，可放入 $B_{3r}$。增加所有缺边并恢复临界强度，由有限柱二点的 Ginibre 单调性再取长时间指数率，
$m_{3r}\le\log(\Lambda_0(\epsilon)/\Lambda_1(\epsilon))$。最后 $m_r\ge c/(8r+1)^2$ 由[虚角平摊](landing.md)成立，和 (2) 合并即得 (1)。临界性只用于从内点抵达所选侧壁的多项式下界。
