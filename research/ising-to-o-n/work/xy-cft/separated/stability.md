# 四点 Wick 缺损小时，双副本的衰减核逼近确定预解式

**有限图及极限推导，待复核。** 用[双副本删圈](erasure.md)，从零背景和全振幅开始。$D$ 是任意非空有限顶点集，包含在所用有限图中。只读两端均在 $D$ 中的二点核，允许开迹走出 $D$。记 $n=|D|$，取任意单位 $X>0$，令
$$
     g=G|_{D\times D}/X,\qquad
     k(t)=K(t)|_{D\times D}/X,\qquad
                  \max_i\sum_j g_{ij}\le B,\quad B\ge1 .
$$
下文各和式仅在 $D$ 上取。给 $0\le w_i\le B$，置 $V=\operatorname{diag}w$，删圈用速率 $v_i=w_i/X$，集外为零。定义
$$
 \begin{aligned}
    W_{ix}(a;t)
       &=X^{-2}\sum_{j,l} a_j a_l\,\mathcal W_{ix;jl}(t),\\
    \epsilon
       &=\frac1n\sum_{i,x} g_{ix}\sqrt{W_{ix}(\mathbf1;0)} .
 \end{aligned}
$$
各 $\mathcal W$ 取[生存律](erasure.md#同一个缺损的生存律)的真实四点缺损，初值为
$G_{ij}G_{xl}+G_{il}G_{xj}-\langle z_i z_x\bar z_j\bar z_l\rangle$。
$\epsilon$ 不读 $w$，也不读任何删圈样本。

## 结论

设 $0\le t\le T<\infty$。存在只依赖 $B,T$ 的常数 $C,c>0$，使
$$
   \boxed{\qquad
       \frac1n E\left\|(k(t)-b_t)h\right\|_2^2
                 \le C\epsilon^c \|h\|_\infty^2,\qquad
               b_t=(g^{-1}+tV/2)^{-1} .
     \qquad}                                                        \tag{1}
$$
此处 $h$ 为任意确定实向量，并不要求真图上有对称的逐样本 $k$。对期望取 Jensen 即得实际 $\alpha$ 开迹衰减核与 $b_t$ 的比较，因为
$$
       E k_{ij}(t)= X^{-1}
          \int \exp\left[-\frac tX\sum_x w_x T_x(\gamma)\right]
                                                       \,dM_{ij}(\gamma)
$$
由[删圈恒等式](erasure.md#删圈与改变初始荷)成立。这里 $M_{ij}$ 是一份源 $i-j$ 与一份真空按和方向重配的开迹测度，总质量 $G_{ij}$。不涉及单份普通桥。

## 跟随确定解的测试

先取 $\mathbf1\le f\le 2\mathbf1$，记
$$
    f_s=(I+s Vg/2)f,\quad b=gf,\quad
    M=k(s) f_s,\quad \widetilde M=k(s)^\mathsf T f_s,\quad
    N=M-b,\quad \widetilde N=\widetilde M-b.
$$
有 $b_s f_s=b$，$1\le(f_s)_i\le 2+TB^2$。以 $L=2B$ 记 $b$ 的一致上界。由[漂移](erasure.md#有向二点核的微分)，$N$ 的漂移为 $-k V N/2$。由[同一行的二次变差](erasure.md#同一行的二次变差由-wick-缺损控制)，$N_i^2$ 的漂移上界为
$$
             \sum_x w_x k_{ix}
                  \left(\tfrac12 W_{ix}(f_s;s)-N_i N_x\right).
                                                                    \tag{2}
$$
这里及以下 $k$ 是时刻 $s$ 的矩阵。由缺损的逐项非负和去掉其末项，
$$
                0\le W_{ix}(f_s;s)\le 2 M_i M_x.                   \tag{3}
$$
若把 (2) 中的两项分别作无条件估计，会遇到同一背景下三个有向核的乘积。以下只用二阶估计。

## 分行和求和

记 $A_i=\{M_i>2L\}$。在 $A_i\cup A_x$ 上，(2) 的括号由 (3) 至多为
$$
      b_i M_x+b_x M_i-b_i b_x
         \le 2L(M_i\mathbf1_{A_i}+M_x\mathbf1_{A_x}).
$$
因为 $f_s\ge\mathbf1$，乘 $w_x k_{ix}$ 后对 $i,x$ 求和，上界为
$$
       C\sum_i\mathbf1_{A_i}(M_i^2+\widetilde M_i M_i)
                     \le C'\sum_i (N_i^2+\widetilde N_i^2).         \tag{4}
$$
最后一步用 $M_i>2L$ 时 $M_i\le 2N_i$ 且 $L\le N_i$。以下 $C$ 可随 $B,T$ 变动。

在 $A_i^c\cap A_x^c$ 上，用 $2|N_i N_x|\le N_i^2+N_x^2$，乘权求和后至多为
$$
      C\sum_i\mathbf1_{A_i^c}(M_i+\widetilde M_i)N_i^2
                     \le C'\sum_i(N_i^2+\widetilde N_i^2).
$$
确实在该处 $|N_i|\le 2L$，若 $\widetilde M_i>2L$ 再用
$\widetilde M_i\le 2\widetilde N_i^2/L$ 即可。

剩下仅有两行和均受控时的缺损。由 (3) 其平方至多 $8L^2 W_{ix}(f_s;s)$，而
$$
      E W_{ix}(f_s;s)\le(2+TB^2)^2 W_{ix}(\mathbf1;0),\qquad
                      E k_{ix}^2\le g_{ix}^2 .
$$
第一步用同一连接型的生存律，并利用 $f_s$ 非负。由 Cauchy，
$$
 \sum_{i,x} E\left[
     \mathbf1_{A_i^c\cap A_x^c} w_x k_{ix} W_{ix}(f_s;s)\right]
                                               \le C n\epsilon .   \tag{5}
$$

先在任一局部停时 $\tau$ 前积分 (2)，可取某一半径低于 $1/m$ 或某一背景荷绝对值大于 $m$ 的首时。停前状态在有限个荷与紧半径区间内，跳后读数的二阶积分由 (2) 的[背景改变](erasure.md#删圈与改变初始荷)或直接消去一步权的分母有界。停时对 $\eta$ 方向反号不变。对 (4) 等逐样本项乘停前指标后取期望，$N$ 与 $\widetilde N$ 的平方和有相同的积分；(5) 中直接去掉停前指标。故
$$
 E\|N(t\wedge\tau)\|_2^2
    \le C n t\epsilon +C\int_0^t E\|N(s\wedge\tau)\|_2^2\,ds .
$$
因 $N(0)=0$，由 Gronwall 和 Fatou，令 $m\to\infty$ 得
$$
      \frac1n E\left\|(k(t)-b_t)(I+t Vg/2) f\right\|_2^2
                            \le C\epsilon .                       \tag{6}
$$
取 $\mathbf1$ 再取 $\mathbf1+f_+$、$\mathbf1+f_-$ 并作线性组合，(6) 对任意确定实 $f$ 成立，右边增至 $C\epsilon\|f\|_\infty^2$。

## 撤去测试的变化

由 $E k_{ij}^2\le g_{ij}^2$，对任意确定 $d$ 有
$$
       (E\|k(t)d\|_2^2)^{1/2}\le\|g |d|\|_2\le B\|d\|_2 .
$$
$b_t$ 的算子范数也不超过 $B$。记 $A=I+tVg/2$，$H=I+t V^{1/2}g V^{1/2}/2$。则
$$
                A^{-1}=I-\tfrac t2 V^{1/2}H^{-1}V^{1/2}g .
$$
$H$ 的谱在 $[1,C_0]$ 内，取 $C_0=2+T B^2$。将 $H^{-1}$ 换作
$C_0^{-1}\sum_{j=0}^{m-1}(I-H/C_0)^j$，代入右式得 $P_m$。在二范数上 $\|I-A P_m\|\le C(1-C_0^{-1})^m$。各行绝对和有界还给出 $\|P_m\|_{\infty\to\infty}\le C 3^m$。在 (6) 取 $f=P_m h$，余项用前面的二范数比较，得
$$
  n^{-1} E\|(k(t)-b_t)h\|_2^2
     \le C\left(9^m\epsilon+(1-C_0^{-1})^{2m}\right)
                   \|h\|_\infty^2 .
$$
$0<\epsilon<1$ 时取 $m$ 为 $\log(1/\epsilon)$ 的充分小固定倍数向上取整，$\epsilon=0$ 时令 $m\to\infty$，其它情况直接用二范数比较，得到 (1)。

## 三维无接触的 Wick 子列

取三维最近邻自由 XY 的 $\beta_\chi$，$X_R=\sum_{|z|_\infty\le R}G(0,z)$。设沿 $R\to\infty$，
$$
          \frac{1}{X_R}\sum_z G(0,z)\delta_{z/R}
                     \ \longrightarrow\ g_\infty(y)\,dy
$$
在有界集上弱收敛，原点没有额外接触项，并设按此单位的四磁矩对固定平滑窗收敛到复 Wick 配对。取有界正体积 Jordan 域 $D_*$，$D=R D_*\cap\mathbb Z^3$。令 $\mathcal G$ 为 $L^2(D_*)$ 上的核 $g_\infty(x-y)$，$V$ 为有界连续非负函数 $w$ 的乘算子，在格点取相应采样。则对任意有界连续 $h$ 及固定 $t\ge0$，沿该列有
$$
       \boxed{\quad E k(t) h\ \longrightarrow\
                  (I+t\mathcal G V/2)^{-1}\mathcal G h
                      \qquad\text{在 }L^2(D_*)\text{ 中}.\quad}    \tag{7}
$$
用格胞阶梯函数嵌入。每个 $R$ 先取自由盒穷竭，或取足够大的自由盒对角列。由 (1)，对应随机读数也按位置和删圈样本的联合平方均值收敛。这里不要求 $g_\infty^2$ 局部可积，因而包括 $g_\infty(y)=c|y|^{-2}$。

说明极限步骤。固定 $R$，自由盒上的初值二点与四点均收敛；衰减式只用原来的指定开迹及其配对时间，[固定中性荷的开迹有限](../../embedding/association/alpha-prefix.md)允许用有限步传极限。对随机余图的平方误差则只需在 (1) 取穷竭上极限。

由[滑动红外及坐标压缩](../../infrared/scale.md)，初值 $g$ 的行和在 $D$ 上一致有界，且 $|i-x|_\infty\ge\rho R$ 时
$g_{ix}\le C_\rho/n$。原始四点缺损逐项非负，故
$$
             \frac1{n^2}\sum_{i,x} W_{ix}(\mathbf1;0)\ \to\ 0 .
$$
确实，只须用一份固定平滑非负窗从上覆盖 $D_*$ 的四根并用四阶 Wick 极限。近对部分有 $W_{ix}(\mathbf1;0)\le 2B^2$。先在远对用 Cauchy，再按近对行和计费，
$$
        \limsup_R\epsilon
          \le C\limsup_R X_{\lceil\rho R\rceil}/X_R
          \le C\int_{|y|_\infty\le2\rho}g_\infty(y)\,dy .
$$
送 $\rho\downarrow0$ 即得 $\epsilon\to0$。若极限含接触项，此步需另行控制近对的加权缺损。

最后，$g$ 对固定连续测试强收敛到 $\mathcal G$。可先用紧支连续函数在全空间卷积，弱收敛对紧集内的测试平移一致，再以统一的行列和界及 Jordan 边界作二范数逼近。故 $g$ 作为格胞上先取平均再作用的算子强收敛。用上一节一致逼近 $H^{-1}$ 的多项式，$b_t h$ 也有相应强极限。结合 (1) 即得 (7)。整个推导只使用二点及四点的收敛，未预设更高磁矩、路径极限或尺度协变。

(7) 只给总占据的 Laplace 变换。若右侧为非局部算子的预解式，仍需排除开迹以趋零的定标时间跨过正宽空隙，才能由几何连通性排除这一极限。
