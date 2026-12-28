# 同键高谐波与向前计数的严格增量

**研究推导，待复核。** 三维最近邻零场铁磁 XY。先在自由盒给出一张键镜上任意同向高谐波的严格比较。取临界全格自由态及 W 后，移到[按配分共同归一的错缝](holonomy.md#结论)。对角型的向前、向后计数方差之差中，同键部分有严格的正主项，包括同键两枚不同标号的贡献。

## 一张键镜

有限自由盒关于一张半整数坐标面反射不变，$\beta>0$。各穿面键从负侧指向正侧，令 $D_e\theta$ 为终角减起角，$I_j=I_{|j|}(\beta)$ 是 $e^{\beta\cos t}$ 的第 $j$ 个 Fourier 系数。对正整数 $l$ 置
$$
   c_l=\inf_{a\ge1}
       \frac{I_{a-l}-I_{a+l}}{I_{a-1}-I_{a+1}}>0 .
$$
这里 $a$ 取整数。分子分母严格正由 $I_{j-1}-I_{j+1}=2j I_j/\beta$ 逐步相加可知。由级数 $I_{j+1}/I_j\le\beta/(2(j+1))$，固定 $l>1$ 时比值在 $a\to\infty$ 趋于无穷，$c_1=1$。

取不同的穿面键 $e,f$。则对任意正整数 $l,j$，
$$
 \boxed{\quad
   \left\langle\sin(lD_e\theta)\sin(jD_f\theta)\right\rangle
    \ \ge\ c_l c_j
          \left\langle\sin(D_e\theta)\sin(D_f\theta)\right\rangle
    \ \ge\ 0 .
 \quad}                                                             \tag{1}
$$
特别当 $0<\beta\le12/25$ 时，
$$
                c_2=2 I_2/I_1 .
$$
确实 $a=1$ 给这个比值。$a\ge2$ 时比值为 $[(a-1)I_{a-1}+(a+1)I_{a+1}]/(a I_a)$，至少 $2(a-1)/\beta$，而 $2I_2/I_1\le\beta/2$。

### 定向计数的二元子式

在每对镜像点写 $\theta^\pm=\omega\pm\delta$，取两份独立 Haar 角，见[边界定向](wall.md#两个角与一张有向表)。将每对同侧边的权按 $2\beta\cos\nabla\omega\cos\nabla\delta$ 展开，重数记为 $m_b$。每枚穿面键保留 $e^{\beta\cos(2\delta)}$。$\omega$ 积分是给定重数后公平独立定向满足平衡的概率。因此只需处理所有顶点度数 $d_v$ 均为偶数的 $m$。

置 $z_v=e^{2\mathrm{i}\delta_v}$。在 $\delta$ 积分中，先删去两枚测量键的穿面权。所余 Laurent 展开为
$$
    2^{-\sum_b m_b}\prod_v z_v^{-d_v/2}
            \prod_{b=uv}(z_u+z_v)^{m_b}
           \prod_{v\in H\setminus\{e,f\}}
              \exp\left(\frac{\beta}{2}(z_v+z_v^{-1})\right),
$$
其中 $H$ 为半图中的穿面点，穿面键按其正侧端点命名。其余变量取零次系数，仅余 $z_e^a z_f^b$ 的系数记为 $D(a,b)$。这些数非负且 $D(-a,-b)=D(a,b)$。对 $a,b\ge1$ 有
$$
                      D(a,-b)\ge D(a,b).                            \tag{2}
$$

说明所需的多项式论证，参照[两端荷的实根证明](../xy-cft/mirror/temperature.md#删边后的一荷与多荷)。先给测量点也加入强度 $\epsilon>0$ 的穿面权，把每个强度 $s$ 的指数因子换成
$$
       (1+s z_v/(2M))^M(1+s z_v^{-1}/(2M))^M .
$$
清去各变量的负幂，得到非负线性式的积，在所有变量的开上半平面中不为零。抽取某变量的给定系数由求导及置零得到，保持这一性质或给零。求导可用单变量根的凸包性质，置零从开半平面趋近后用 Hurwitz 定理。

对保留的两变量再分别求任意阶导数，记所得多项式为 $p(z,w)$。当 $p(0,0)>0$ 时，
$$
     p(0,0)\,\partial_z\partial_w p(0,0)
          \le\partial_z p(0,0)\,\partial_w p(0,0).
$$
事实上对充分小的 $u>0$，$p(\mathrm{i}u,w)$ 的全部根在闭下半平面，故 $\partial_w p(\mathrm{i}u,0)/p(\mathrm{i}u,0)$ 的虚部非正。除以 $u$ 后送零即得。$p(0,0)=0$ 时由系数非负即可。于是二元系数表每个相邻二阶子式均非正，阶乘因子正好相消。

先送 $M\to\infty$，用单位环上一致收敛。此时 $\epsilon$ 仍正，所有保留的二元系数严格正，因为可先取一份平衡定向，再由两个指数提供任意位置的系数。故沿矩形将相邻比值相乘，得到任意二阶子式非正。最后送 $\epsilon\to0$。取两行 $-a,a$ 和两列 $-b,b$，由共同反号对称即得 (2)。

### 恢复两枚穿面权

两个正弦插入的 $\delta$ 积分正好是
$$
  \frac{1}{2}\sum_{a,b>0}
       \big(D(a,-b)-D(a,b)\big)
       (I_{a-l}-I_{a+l})(I_{b-j}-I_{b+j}).
$$
这是分别取正负下标后合并所得，零下标无贡献。每项非负，按 $c_l,c_j$ 的定义比较，再乘回原 $\omega$ 积分和展开系数，除以同一配分，得 (1)。

## 同向的多枚穿面键

另取非空有限表 $S\subset H\setminus\{f\}$，每个 $l_e$ 为正整数。记
$$
     D_L\theta=\sum_{e\in S} l_e D_e\theta,\qquad
     \rho_l=\inf_{a\in\mathbb{Z}}
              \frac{\sqrt{I_{a-l} I_{a+l}}}{I_a}>0 .
$$
后一个严格下界由 $I_a=(\beta/2)^a(1+O_\beta(1/a))/a!$ 于 $a\to+\infty$ 得出。对任意 $e_0\in S$ 有
$$
 \boxed{\quad
    \left\langle\sin(D_L\theta)\sin(D_f\theta)\right\rangle
       \ge \rho_1\left(\prod_{e\in S}\rho_{l_e}\right)
            \left\langle\sin(D_{e_0}\theta)\sin(D_f\theta)\right\rangle .
 \quad}                                                             \tag{3}
$$

仍固定 $m$，现在保留全部穿面权。将 $S$ 上指数指定为整数表 $u$，$f$ 处指定为 $b$，其它指数均取零，记所得系数为 $A(u,b)$。它严格正。用上节的二元子式，任意固定其它指数时，$A(u,1)/A(u,-1)$ 关于 $u$ 的每一分量不增。以 $v$ 表只在 $e_0$ 取一的表，有
$$
      A(L,-1)-A(L,1)
         \ge \frac{A(L,-1)}{A(v,-1)}\big(A(v,-1)-A(v,1)\big).
$$
右侧括号由 (2) 的同一证明非负。将 $S\cup\{f\}$ 上的穿面权暂时抽出，未卷积的系数共同反号不变。在每对相反下标上用算术几何平均，
$$
   A(L,-1)\ge \rho_1\left(\prod_{e\in S}\rho_{l_e}\right)A(0,0).
$$

还有 $A(v,-1)\le A(0,0)$。在上述多项式逼近中，把每个穿面因子清去负幂后写成
$$
    (z_*+\beta z_v/(2M))^M(z_v+\beta z_* /(2M))^M .
$$
加上的变量 $z_*$ 使整个积齐次。抽取 $e_0,f$ 之外各点的中心系数，并抽 $z_*^{M|H|}$，余下两个点恰保留原来的指数和为零的一条线，因为每个顶点的中心次数为 $d_v/2+M\mathbf{1}_{v\in H}$。所得二元齐次多项式仍在两个开上半平面内不为零。将第二个变量置一后只有非正实根，系数对数凹，关于中心对称。故中项最大，送 $M\to\infty$ 得上述比较。代回前式并按 $m$ 求和即证 (3)。

## 原格流投影

以下取 $\beta=\beta_\chi$ 及 W。沿第 $i$ 轴正向的单键 $e$ 定义
$$
      A_l=\Lambda_i(\sin(lD_e\theta)),
$$
$\Lambda_i$ 用[单分量泛函 (5)–(6)](length.md#单分量的有号泛函)。先固定两键取对称自由盒耗尽，再让 $f$ 沿切向格轴移至无穷。用[真角流的二点系数](noether.md#反对称化及定号)及 $j_i=\beta\sin D_e\theta$，(1)、(3) 给
$$
  \boxed{\quad
      A_l\ge c_l/\beta>0,\qquad A_1=1/\beta,\qquad
      \Lambda_i(\sin(D_L\theta))
            \ge \rho_1\left(\prod_{e\in S}\rho_{l_e}\right)/\beta>0 .
   \quad}                                                           \tag{4}
$$
这里可在两个切向方向的正、负远端作平均。换用半格镜面上的穿面键只须让 (6) 的远端从该镜开始读，泛函在共同格移下不变。

## 单位荷的向前计数

取[平均错缝](holonomy.md#结论)中的对角型。$R$ 沿二幂，$n/R$ 留在固定正紧区间，$\nu=e_1+e_2$，$w=e_1-e_2$。周期为 $n\nu+k w,Rw,R e_3$。将 $0\le k<R$ 和所有时间净绕数一的逐点平衡有向重数表按[计数权](turn.md#两个读数)共同归一，$t=\beta/2$，期望记为 $E$。对 $i=1,2$，以
$$
        m_{x,i}^+=m_x(e_i),\qquad m_{x,i}^-=m_{x+e_i}(-e_i)
$$
数同一条无向边的两个走向。每个时间半步上总向前数减总向后数等于一。令 $(m)_l$ 为下降阶乘。对每个固定 $l\ge1$ 有
$$
 \boxed{\quad
   \frac{1}{2n}\sum_{x,i}
     E\big[(m_{x,i}^+)_l-(m_{x,i}^-)_l\big]
            =t^{l-1}\beta A_l+O_l(R^{-\eta})
            \ \ge\ t^{l-1} c_l+O_l(R^{-\eta}) .
 \quad}                                                             \tag{5}
$$
$l=1$ 时左侧恒为一。

同一公式也能用于 (3) 中的表。对每个 $i$ 取一份立方像，将各条键的起点记成 $x+y_e$，$y_e\cdot e_i=0$，在两条法向上使用同一图形。将 (5) 中 $(m_{x,i}^{\pm})_l$ 换成
$$
       \underset{\epsilon}{\operatorname{Av}}
           \prod_{e\in S}(m_{x+\epsilon y_e,i}^{\pm})_{l_e} ,
$$
其中 $\epsilon$ 遍历两个切向坐标的全部反号。右端把 $l$ 换成 $\sum_e l_e$，$A_l$ 换成 (4) 的多键泛函，$c_l$ 换成相应的 $\rho$ 乘积。误差常数可依赖固定的表。

**证明。** 用 $\langle\,\cdot\,\rangle_*$ 表总荷一、$w$ 动量零的归一柱迹，在时域内部插入，见[平均错缝的迹 (5)](holonomy.md#平均错缝)。取有向边权 $e^{\mathrm{i}(\theta_x-\theta_{x+e_i})}$。在远离测试支撑的时间缝上指定总荷。标记 $l$ 份同向副本并按阶乘消去，见[单次计数的换元](turn.md#绕数的选择)，两走向相减给
$$
      E\big[(m_{x,i}^+)_l-(m_{x,i}^-)_l\big]
          = -2\mathrm{i}\, t^l
             \left\langle\sin(lD_{(x,x+e_i)}\theta)\right\rangle_* .
$$
多键时将标记分开，指数相乘给同样的总角，全部插入都不碰指定荷的时间缝。

在位置求和中，将正弦及 $j_i$ 都改成从零和从 $-e_i$ 出发的两份平均，再整体平移。多键时同时做所列切向平均。所得正弦 $O_i$ 在第 $i$ 轴反射下为奇，其余轴反射下为偶，内部按行列式变换。记 $j_i^\circ$ 为相应的居中键流。由[流投影和余幂 (5)](length.md#单分量的有号泛函)，
$$
   m_s\big(O_i-\Lambda_i(O_i)j_i^\circ\big)
                                 \le C s^{-2-\eta}
$$
于全部充分大的 $s$。此处 $m_s$ 是[自由盒一阶预测](../xy-cft/stress/gate.md)。由投影的平移不变性和切向偶性，$\Lambda_i(O_i)$ 即 (4) 中的数。

取 $s$ 为 $R$ 的充分小固定倍数。用[开放端估计 (3)–(4)](section.md#两个开放端)，在中间切出该盒并作[局部续接](../xy-cft/screen/period.md)，差的每个单位本征态对角读数至多 $C R^{-2-\eta} e^{cR E_a}$。其中 $E_a$ 是真空单位下的能量，端区宽度可使 $c<n/(2R)$。按 $e^{-n E_a}$ 求和，由热迹上界和[单位荷零动量的分母下界 (5)](holonomy.md#平均错缝)，归一迹中误差为 $O(R^{-2-\eta})$。在 $2n R^2$ 个位置求和再除以 $2n$，误差为 $O(R^{-\eta})$。剩下的是 $l=1$ 的计数恒等式乘 $t^{l-1}\beta\Lambda_i(O_i)$，即得 (5)。

## 同键项与异键项

对每条正向时间边 $b=(x,x+e_i)$ 写 $\sigma_b=1$ 于 $i=1$，$\sigma_b=-1$ 于 $i=2$。令
$$
     T_\pm=\sum_b\sigma_b m_b^\pm,\qquad
     Y_D=T_++T_-,\qquad B=(T_+-T_-)/(2R).
$$
横向反射保持联合权，$E T_+=E T_-=0$。在方差差中记
$$
 \begin{aligned}
    H_{\mathrm{same}}&=\sum_b E[(m_b^+)^2-(m_b^-)^2],\\
    H_{\mathrm{diff}}&=\sum_{b\ne c}\sigma_b\sigma_c
                     E[m_b^+m_c^+-m_b^-m_c^-] .
 \end{aligned}
$$
异键按有序对求和。由 $m^2=m+(m)_2$ 及 (5)，
$$
  \boxed{\quad
     \frac{H_{\mathrm{same}}}{2n}
        =1+t\beta A_2+O(R^{-\eta}),\qquad
     1+t\beta A_2\ \ge\ 1+\beta I_2/I_1>1 .
    \quad}                                                          \tag{6}
$$

另一方面，[平均错缝的一阶矩 (2)](holonomy.md#结论)给
$$
     \frac{H_{\mathrm{same}}+H_{\mathrm{diff}}}{2n}
          =\frac{\operatorname{Var}T_+-\operatorname{Var}T_-}{2n}
          =\frac{R}{n}E[Y_D B]\ \longrightarrow\ 4t L_D.             \tag{7}
$$
所以只要异键部分在一列无界 $R$ 上满足
$$
           \frac{H_{\mathrm{diff}}}{2n}
                    \ge -1-\beta I_2/I_1+c,\qquad c>0 ,
$$
就有 $L_D>0$。同一键镜上间隔固定且同轴的两边，在切向平均后由 (3)–(5) 也有正贡献。上述比较尚未给全部异键的合计下界。
