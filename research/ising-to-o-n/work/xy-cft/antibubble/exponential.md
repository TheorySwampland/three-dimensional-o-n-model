# 过大磁化率下的场端开迹有指数时间律

**原格研究推导，待复核。** 三维最近邻铁磁 XY 在自由磁化率端点 $\beta_\chi$ 的齐次正场 $h$ 全格磁化为 $m=M(h)$。写
$$
  \chi=m/h,\quad \lambda=hm,\qquad
  G(i,j)=\langle Y_iY_j\rangle_0,\quad Y_i=\sin\theta_i,\quad X_i=\cos\theta_i.
$$
这里 $G$ 为全格自由态的单分量核。给定 $R=R(h)$ 令
$$
 B_*=\sum_{|x|_\infty\le R}G(0,x)^2+
                  \chi\sup_{|x|_\infty>R}G(0,x).
$$
沿一列正场假设
$$
                      e=B_* /(m^2\chi)\longrightarrow0 .              \tag{1}
$$
在[全格距磁极限 W](../normalization.md)下，若 $m\asymp a_s$、$q=hms^3\to0$，则可使 (1) 成立。确实先取 $R=Ls$，近端用 $4\Delta<3$ 得到 $O_L(q)$，远端上极限至多为 $C L^{-2\Delta}$，再对角选取。也可用[增长纪录](scale.md#条件时间方差)的两尺度估计。

## 开迹律

先用体积 $V$ 的等边周期盒，$\Lambda=Vhm$ 仍用全格 $m$。按[场端与份额](../conductance/partner.md#一枚场端)在两份物理场均为 $h$ 的双份图上读一层开迹。对每条开迹 $\gamma$ 把它在全部点的单纯形份额相加，记为 $\ell_\gamma$，包括重访。则
$$
   \boxed{\qquad
    \frac1{\Lambda} E\sum_{\gamma}\delta_{\ell_\gamma/\chi}
         \ \Longrightarrow\ \mathbf1_{x>0}e^{-x}\,dx .
         \qquad}                                                     \tag{2}
$$
这里先对各场令 $V\to\infty$，然后沿 (1) 取极限。对连续至多线性增长函数，积分的上极限、下极限均如 (2)，不需要先构造全格的配对。特别地，给定重数及编号，令 $p_\gamma$ 为另一层把这条迹的两枚末端再配在一起的概率。若 $a=hM'(h)/m\to a_0$，则
$$
 \boxed{\quad
   \liminf_h\liminf_V
      \frac{E\sum_\gamma p_\gamma\ell_\gamma}{Vm^2}
             \ge a_0+(1-a_0)\log(1-a_0).
 \quad}                                                              \tag{3}
$$
右端按连续延拓取值。在 $a_0>0$ 时严格为正。相较于[只用一次投影的估计](../conductance/variance.md#一阶读数留下的正项)，这里无须 $\dot a,\ddot a$ 的假设或数值门槛。

## 纯横向耦合与纵向耦合

取两份独立物理自旋，用撇区分。记 $\langle\cdot\rangle_H$ 为两份均在纵场 $H$ 下的期望，$m_H=M(H)$，$\chi_H=m_H/H$。以下压强上界先在大自由盒证明。取 $h/2\le H\le 2h$，于是 $m_H\asymp m,\ \chi_H\asymp\chi$。对实数 $w$ 且 $|w|\chi_H\le1/2$，
$$
 \begin{aligned}
 \frac1V\log\left\langle e^{w\sum_i Y_iY_i'}\right\rangle_H
           &\le C w^2 B_* ,\\
 \frac1V\log\left\langle e^{w\sum_i X_iX_i'}\right\rangle_H
           &\le w m_H^2+C w^2(B_*+m_H^2\chi_H)\qquad(w\ge0).
 \end{aligned}                                                       \tag{4}
$$
关键在于 $B_*$ 中只有一小段的平方和，不能在大盒中用全盒零场算子范数。

为证，将交叉指数逐项展开。在每份中按[实际配偶取路](../arm/vacuum.md#记号与抽路)，允许两层分别有此前抽路产生的振幅削弱 $p,p'$。每条横路或两枚指定纵腿之间的路在其当前图上的质量为 $K_{p,H}(i,j)$。一枚纵腿接到实际场边则质量为 $m_{p,H}(i)$。由所引 (1)，
$$
 K_{p,H}(i,j)\le G(i,j),\qquad
 m_{p,H}(i)\le m_H,\qquad
 \sum_j K_{p,H}(i,j)\le\chi_H .
$$
所以任意两张削弱图、任意两点有
$$
      \sum_z K_{p,H}(i,z) K_{p',H}(j,z)\le C B_*                     \tag{5}
$$
由 Cauchy 并各自以本端为中心切开近远即可。抽路时若有多个端点同址，始终给它们不同标号。

将交叉指数的 $d$ 个指定标号看成顶点。每层对顶点作配对，纵向情形还可有单点接到该层实际场边。两套配对合并得到交替圈及两端为单点的交替链。每取一个分量，可以先在当前图上对它的全部路作积分，其余分量留在两张余图上。对每个有 $d$ 个顶点的圈，合计位置及该圈的指定接法，除接法数外的费用至多
$$
                        C V B_*\chi_H^{d-2}.
$$
确实，任取起点，沿圈依次读最先的 $d-2$ 条路，每次对下一位置求和只付 $\chi_H$。剩下两条路分别在两层，可先对共同位置用 (5)。这也包括长度二的圈。对链，从一个单点开始沿链读路，链首、链尾分别付 $m_H$，中间每步付 $\chi_H$，故至多 $V m_H^2\chi_H^{d-1}$。先对以后分量用一致上界可使这里的次序合法。每组 $d$ 枚标号上的连通接法至多 $2d!$，按次序及首步所在层记录即可。单顶点链只有一种。用指数生成函数对分量分拆求和，取对数后由 $|w|\chi_H\le1/2$ 的几何级数得 (4)。横向没有单点，所有圈长度偶。这个论证与[两层弱耦合](../arm/vacuum.md#双边指数)的区别是保留了每条路所处余图的行和。

令 $\bar X_i=X_i-m_H$。在周期盒的上极限，若 $|w|\chi_H$ 充分小，则
$$
       \limsup_V\frac1V
          \log\left\langle e^{w\sum_i\bar X_i\bar X_i'}\right\rangle_H
               \le C w^2 (B_*+m_H^2\chi_H).                        \tag{6}
$$
先用指数展开中同一矩的平方，将 $w$ 换成 $|w|$。对非负 $w$ 改场到 $H_1=H-wm_H$，剩下 $w\sum X_iX_i'$ 和常数 $Vwm_H^2$。固定场后的单位体积配分对数在自由盒与周期盒下相差趋零，由边界键的总强度即可。单份压强差为 $-wm_H^2+O(w^2m_H^2\chi_H)$，因 $0\le M'(v)\le M(v)/v$，在所用场段 $\chi_v\lesssim\chi_H$。据此把 (4) 应用到 $H_1$ 即得 (6)，略微放宽 $H$ 的固定倍率不改变证明。下文用 (4) 也均可取周期盒上极限。

## 反向横场的二阶压强

在周期盒中记
$$
 F_t(u)=\left\langle
     \exp\left(\frac{t}{\chi}\sum_i Y_iY_i'
                          +h u\sum_i(Y_i-Y_i')\right)
                    \right\rangle_h .
$$
存在与场无关的 $t_0,u_0>0$，使 $0<t<t_0$、$u$ 为实数或纯虚数、$|u|<u_0$ 时
$$
  \boxed{\qquad
      \limsup_V\frac{\log|F_t(u)|}{\Lambda}
            \le \frac{u^2}{1+t}+C(|u|^4+e).
       \qquad}                                                       \tag{7}
$$
在纯虚轴上右侧首项为负。

将两份角整体分别平移 $v=u/(1+t)$ 和 $-v$。纯虚平移用整函数的周期性移围道。写 $c=\cos v,\ z=\sin v$，新两个纵场均为
$$
           H=h(c+uz).
$$
它是实数，在 $[h/2,2h]$ 内。其余作用为
$$
 \begin{aligned}
     &\frac{t}{\chi}\sum_i\left[c^2 Y_iY_i'
              -z^2 X_iX_i'+cz(X_iY_i'-Y_iX_i')\right]\\
     &\hspace{24mm} + h(uc-z)\sum_i(Y_i-Y_i').
 \end{aligned}
$$
把 $X_i=m_H+\bar X_i$ 和撇项代入。$|m_H-m|\lesssim m |u|^2$，进而
$$
       |h(uc-z)-tcz m_H/\chi|\lesssim h |u|^3 .
$$
纯虚 $u$ 时取模可直接去掉全部虚项。两份改场与展开后的常数合计，除以 $\Lambda$ 后在体积极限为
$$
    2(c+uz-1)-t z^2 m_H^2/m^2+O(|u|^4)
        =2uv-(1+t)v^2+O(|u|^4)
        =u^2/(1+t)+O(|u|^4).
$$

剩余项逐个用固定指数的 Hölder 估计。$YY'$ 项用 (4)，$\bar X\bar X'$ 项用 (6)，均至多付 $C\Lambda(e+|u|^4)$，这里及以下按单位体积上极限理解。线性余项的系数至多为 $O(h|u|^2)$，可用单份恒定场向量的长度及 $M(v)\lesssim m$ 直接估压强。对 $\bar X$ 的线性项再用 $M'(v)\lesssim\chi$。二者每项至多付 $C\Lambda |u|^4$。最后，若 $|w|\le C_0 t|u|/\chi$，取 $b=C_0 t/\chi$ 和 $d=w^2/b$。指数展开后对次数及标号位置一同用 Cauchy，
$$
  \left\langle e^{w\sum_i\bar X_i Y_i'}\right\rangle_H
     \le \left\langle e^{d\sum_i\bar X_i\bar X_i'}\right\rangle_H^{1/2}
          \left\langle e^{b\sum_i Y_iY_i'}\right\rangle_H^{1/2}.
$$
左边只在实系数时需要。$C_0$ 可吸收 Hölder 的固定倍数，取小 $t_0$ 后右端仍用 (4)、(6)。各项相加即得 (7)。

## 两个方向的时间差

回到两份独立图的原配对，将 $\theta=\alpha+\delta,\ \theta'=\alpha-\delta$。在两层分别保留无向配对、单纯形份额、闭圈独立公平色号以及余量的两个半参数部分。定义 $H_\delta$ 为差层全部开迹时间加上带色号的闭圈时间及带号余量的总和，$H_\alpha$ 同理。按[带号的单纯形表示](cycle.md#条件符号)，两者同律。于是有精确式
$$
  F_t(u)=
     E\left[\exp\left(\frac{t}{2\chi}(H_\delta-H_\alpha)\right)
          \prod_{\gamma\text{ 属差层}}
                 (1+u^2 e^{-t\ell_\gamma/\chi})\right].             \tag{8}
$$
事实上 $2YY'=\cos 2\delta-\cos2\alpha$，反向场将每枚场腿因子改成
$2h\cos\alpha(\cos\delta+u\sin\delta)$。差层的每条开迹可保持第一色，也可在两端同取第二色得到 $u^2$。后者在带号时间中将该条开迹的时间由正改负。单纯形的分段总参数不随颜色而变，故精确给出 (8)，也允许 $u$ 为纯虚数。有限图展开绝对收敛。

取 $u^2=\pm y$，$0<y<\min(1/2,u_0^2)$。此时右端严格正。将对数放到期望内，由 $E(H_\delta-H_\alpha)=0$ 得
$$
 \log F_t(u)\ge
        \pm y E\sum_\gamma e^{-t\ell_\gamma/\chi}
              - C y^2 E\sum_\gamma 1 .
$$
对每个正场，周期盒磁化极限及导数见[周期极限](../conductance/frequency.md#扣除场端的电阻)。故 $E\sum_\gamma 1/\Lambda\to1$。取 (7) 的两个符号，
$$
 \limsup_V\left|\frac{E\sum_\gamma e^{-t\ell_\gamma/\chi}}{\Lambda}
                     -\frac1{1+t}\right|
              \le C(y+e/y).
$$
先用 (1) 再令 $y\downarrow0$，得到一段开区间的 Laplace 收敛。按[一枚份额的均值](../amplitude/share.md#两方向的共同底图)，(2) 左侧的一阶矩在体积极限为一，故紧。Laplace 唯一性给出弱极限，极限一阶矩仍为一，因而也有线性增长测试的收敛。此即 (2)。

最后，$E\sum p_\gamma/\Lambda$ 在体积极限为 $a$，由[两次独立配对](../../lee/partner.md#两次独立配对)。对每个 $b\ge0$ 有
$$
     p_\gamma \ell_\gamma/\chi\ \ge\
                    b p_\gamma-(b-\ell_\gamma/\chi)_+ .
$$
代入 (2) 后对 $b$ 取上确界即为 (3)。此处读的是一条迹的时间。同一条迹与其它开迹的交点权还须另行比较。
