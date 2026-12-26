# 任意实场中的边界角导数与硬孔接触

**有限图推导，待复核。** [硬孔转角](../../../ising-to-o-n/work/xy-cft/arm/turn.md)使用了角配分比的双侧估计。这里仅取从强轴磁化到弱轴场下实色开路的方向，将[纵向记录后的角圆盘 (1)](../../../ising-to-o-n/work/xy-cft/pressure/pick.md#一个圆盘中的两项变化)用在各向异性图的另一枚场上。可删去柱曲率和内外缓冲的要求，还允许原来已有任意符号的弱轴场。接到[线场响应](../../../ising-to-o-n/work/xy-cft/channel/filament.md)后，每根远腿都保留自己的实际值，允许选择测试线时把整条线的振幅恢复到一。

## 单个位置的角响应

取有限图，记 $Y_i=\cos\theta_i,\ X_i=\sin\theta_i$，作用为
$$
     \sum_{ij}(J_{ij}Y_iY_j+B_{ij}X_iX_j)
       +\sum_i t_iY_i^2+X_h,\qquad
                 J_{ij}\ge B_{ij}\ge0,\quad t_i\ge0,\quad h_i\in\mathbb R .
$$
$X_h=\sum_i h_i X_i$，类似约定用于 $Y$。记 $K_h(x,u)=\langle Y_xY_u\rangle_h$，$m_h(x)=\langle X_x\rangle_h$。允许把顶点振幅吸入所有系数，读数也按相同振幅相乘。任意 $u\ge0$，在原作用上加 $Y_u$ 后记
$$
       a=\langle Y_x\rangle_{h;u},\qquad b=\langle X_x\rangle_{h;u}.
$$
则 $a\ge0$，对两种符号同时有
$$
 \boxed{\qquad
       a^2+(b-m_{h\pm u}(x))^2\le 2a\,K_{h\pm u}(x,u).
       \qquad}                                                     \tag{1}
$$
尤其 $a\le2K_{h+u}(x,u)$，没有 $u$ 的大小限制。另有对任意实数 $s,t$，
$$
       |m_{h+s u}(x)-m_{h+t u}(x)|^2
          \le (s-t)^2 K_{h+s u}(x,u)K_{h+t u}(x,u).                 \tag{2}
$$

**证明。** 写 $\zeta_i=e^{\mathrm i\theta_i}$，以 $z$ 参数化补充场，
$$
       \tfrac12\sum_i u_i (z^{-1}\zeta_i+z\bar\zeta_i).
$$
令 $M(z)$ 是该场下 $\zeta_x$ 的归一化平均。它在 $\Re z>0$ 全纯且实部非负。事实上两种线性源是 $(u_i/z-\mathrm i h_i)/2,(u_i z+\mathrm i h_i)/2$。当 $u_i>0$ 时，均在右半平面。每条普通边是 $\cos(\theta_i-\theta_j),\cos(\theta_i+\theta_j)$ 的非负组合，单点二次项除常数外是 $(t_i/2)\cos(2\theta_i)$。因此按[两源稳定逼近](../../../ising-to-o-n/work/lee/response.md#单点谱表示)，所有耦合对应非负系数的二阶偏导指数，容许两次同一偏导。有限截断的对数偏导有非负实部，取极限得证。$u$ 有零点时用 Hurwitz，分母在 $z=1$ 为正。靠近 $\pm\mathrm i$ 时因实场配分为正，函数在各点邻域内解析。

在 $z=1$ 有 $M(1)=a+\mathrm i b$。而
$$
       M(\pm\mathrm i)=\mathrm i m_{h\pm u}(x),\qquad
       M'(\pm\mathrm i)=K_{h\pm u}(x,u).
$$
确实在这两点补充场为 $\pm X_u$，其对 $z$ 的导数均为 $Y_u$，再用 $Y$ 反号对称。右半平面的 Schwarz–Pick 不等式给
$$
       |M(z)-M(w)|^2
        \le |z-w|^2\,
                 \frac{\Re M(z)}{\Re z}\frac{\Re M(w)}{\Re w} .
$$
常纯虚函数也满足。令 $w$ 由右趋向 $\pm\mathrm i$，$z=1$ 即得 (1)。若 $s>t$，以 $h+(s+t)u/2$ 为底场、$(s-t)u/2$ 为补充场，分别令 $z,w$ 趋向两端得到 (2)。同一方法还允许有限多处读数按非负权求和。指定点变成纯 $Y$ 符号时先取有限 $t_i$，再取实场下的极限。

在 $h=0$ 还能将 (1) 的推论加强为 $a\le K_u(x,u)$。确实 $Z_Y/Z_X$ 表加 $Y_u$ 与加 $X_u$ 的配分比，它随任一振幅增加而不减。将[相位 Rayleigh 比较 (1)](../../../ising-to-o-n/work/lee/phase/rayleigh.md#任意偏移的比较)的线性表由定向差改为上面的整数频率，其双角平方和证明不变。以 $Y_u$ 对应零偏移，$X_u$ 对应源相位偏移，所有频率系数随振幅同增，单点常数相消。故[抽去相同一条路](../../../ising-to-o-n/work/xy-cft/arm/turn.md#转动一组正场)以后的 $Z_Y(p)/Z_X(p)$ 不超过初值。逐路比较即得。这个证明没有给出反方向的常数一估计。

## 一条软线的对齐响应

以下先取 $h\ge0$，给非负概率 $\ell$ 及对称核上盖 $K_h(i,j)\le g(\operatorname{dist}(i,j))$，$g$ 不增。令
$$
      \mathfrak b=\sup_{k\in\operatorname{supp}\ell}\;
        \sum_{ij}\ell_i\ell_j
          g\left(\tfrac12\max\{\operatorname{dist}(k,i),
                                \operatorname{dist}(k,j)\}\right).
$$
则对任意 $t\ge0$ 和任意 $v\ge t\ell$，
$$
 \boxed{\qquad
       K_{h+v}(x,v)
                  \ge \frac{t}{2+t^2\mathfrak b}\, K_h(x,\ell).
       \qquad}                                                     \tag{3}
$$
不要求 $x$ 到 $\ell$ 有正距离，也不要求 $K_h(x,\ell)$ 有下界。先由 (1) 下界为 $\langle Y_x\rangle_{h;v}/2$。在固定非负 $X$ 场和非负 $Y$ 场下，后者随 $v$ 逐项递增。给定 $|Y|$ 后用两色条件 Ising 的 Griffiths 不等式及[振幅格条件](../../../ising-to-o-n/work/os/cluster.md#分量不等式)，两组场分别接共同正号，单点二次权不改变格条件。再对 $t\ell$ 使用[一枚外腿 (1)](../../../ising-to-o-n/work/xy-cft/channel/filament.md#一枚外腿的相对误差)。该文的右半平面证明如本页，横向四点的下界只用上述同色正关联，故仍适用于这里的各向异性。式 (3) 对 $h$ 的非负要求来自这一步。

## 恢复削弱后检验线，回原图读命中

现在取三维最近邻 $\beta_\chi$ 的任意有限自由子图，允许削边，假设[非零全格距磁极限](../../../ising-to-o-n/work/xy-cft/normalization.md)。原振幅 $p_i\in[0,1]$ 同时进入纵场 $X_h$、普通边和读数，$h\ge0$。取直径至多 $D$ 的任意集合 $S$，令 $p'$ 在 $S$ 外与 $p$ 相同，在 $S$ 内恢复到一。记 $K_{p',h}$ 为恢复后图的实横核。令 $C_x$ 是**原振幅**图的真实横色 FK 根簇，$r_x=p_x|\cos\theta_x|$，$J(S)$ 为 $S$ 的全体外邻点。取 $x\notin S$，并令
$$
          H_l=1+\max_{j\le l}T_j,\qquad
     D'= \lceil C D\exp(C\sqrt{\log(2+D)})\rceil,\qquad
          a_D^2=G_\infty(0,D e_1)
$$
末项用全格零场复二点。对任一支于 $S$ 的概率 $\ell$，若
$\ell(Q_l(z))\le A(l/D)^d$ 于 $1\le l\le D$，其中 $d>\Delta$，则
$$
 \boxed{\qquad
     E_{p,h}[r_x\mathbf1_{\{C_x\cap J(S)\ne\varnothing\}}]
            \ \ge\
      \frac{c_{A,d}}{a_D}\,K_{p',h}(x,\ell)\,
       \max\left\{\frac1{H_{D'}\log(2+D)},\
                   \frac{e^{-C\sqrt{\log(2+D)}}}{\sqrt{H_{D'}}}
            \right\}.
       \qquad}                                                     \tag{4}
$$
特别可取线中每层各一枚的等权，不要求余图保留任何一枚线点的振幅。目标集不要求连通。

在恢复图用 $K_{p',h}\le G_\infty$，按[线场的分散条件 (3)](../../../ising-to-o-n/work/xy-cft/channel/filament.md#比磁维数更分散的点权)，$\mathfrak b\le C_{A,d} a_D^2$。在 (3) 取 $t=1/a_D$，使 $v$ 在 $S$ 上趋于正无穷。说明左侧的极限。用[旋转 Ward](../../../ising-to-o-n/work/lee/response.md#正场与分离源)，
$$
            K_{p',h+v}(x,v)=m_{p',h+v}(x)-K_{p',h+v}(x,h).
$$
极限图是移去 $S$ 并保留外部原场，再在 $J(S)$ 上加由恢复点正钉所给的纵场 $u$，其强度至多 $6\beta_\chi$。$S$ 上的原场在第二项中不再贡献，余图上再用 Ward，等于新图的 $K(x,u)$。以这个量作第一接触矩，用[依次探索 (1)](../../../ising-to-o-n/work/xy-cft/arm/ordered.md#结论)及[三阶分格的有限尺度版本](../../../ising-to-o-n/work/xy-cft/smoothing/touch.md#以一阶接触权归一的分格)两种比较，得到 (4) 右侧为新图命中的下界，始终只计 $u$ 的接触。最后[外邻点的随机序](../../../ising-to-o-n/work/xy-cft/arm/turn.md#外号到孔的连接)把新图读数从下传给原图。原有非负纵场不影响这一步，固定孔内振幅后，其外纵轴配分相对于孔内全正的比例仍沿孔外纵振幅递减。若 $S$ 属于已抽真实路径，且会用到的孔边强度有统一正下界、其附近场和度数有界，可接[邻点补开](../../../ising-to-o-n/work/xy-cft/smoothing/touch.md#给定一条已抽路径后的接通)回到含路簇。

(4) 用于普通子图，调用了恢复图上的零场核上盖。只给定盒外横色开闭时，外接会改变恢复图。若外部还给定了互相抵消的纵号，条件纵场可能带负号。这里没有在这些条件律上直接使用 (4)。
