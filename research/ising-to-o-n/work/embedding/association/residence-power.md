# 多标记把一访与驻留估计延到更快的衰减

采用[普通单臂驻留](../../xy-threshold/dormant/residence.md)的三维最近邻零场铁磁 XY 自由极限，固定 $\beta_\chi\le\beta\le\beta_m$。记
$$
 \begin{gathered}
 G(x)=c(o-x),\quad K(x)=c(2o-2x),\quad
 H_{ab}(x)=c(2x-a-b),\quad A(x)=a_{2x-o},\\
 g(d)=G(de_1),\quad k(d)=K(de_1),\quad r_i=2^i,\quad
 X_s=\sum_{Q_s}G,\quad u_s=X_s/s^3,\quad
 M_i=\max_{0\le j\le i}2^{-\lambda(i-j)} r_j^{3/2}\sqrt{k(r_j)} .
 \end{gathered}
$$
距离为最大范数。取任意固定 $0<\lambda<3/2$。下文中较重要的是 $\lambda>1/2$。这时对三标记直接作空间分格可能给出不可和的近距离误差。

## 结论

令 $l=\min(|a-x|,|b-x|)\vee1$，$D=\max(|a-x|,|b-x|)\vee1$，$r_i\le l<2r_i$，则
$$
  H_{ab}(x)\le C u_D\,l^{-3/2} M_i,\qquad
  A(v)\le C l^{-3/2}M_i\quad (|v|\ge l).                              \tag{1}
$$
令 $T_v$ 为从 $o$ 出发的普通无限臂在 $v$ 处的实际总时间。任意固定 $0<c<C'<\infty$ 和 $1\le p<\infty$，
$$
   \left\|\sum_{c r_i\le |v|\le C' r_i} T_v\right\|_p
                                \le C r_i^{3/2} M_i .                 \tag{2}
$$
称 $i$ 合格若 $M_i\le C_0 r_i^{3/2}\sqrt{k(r_i)}$，其中 $C_0\ge1$ 固定。则在 $R=r_i$ 合格时，
$$
 \boxed{\quad
   G(v)\asymp g(R)\asymp u_R,\qquad
   A(v)\asymp\sqrt{K(v)}\asymp\sqrt{k(R)}
                         \quad(cR\le |v|\le C'R).
 \quad}                                                             \tag{3}
$$
此外 $X_s/X_R\le C(s/R)^{3/2-\lambda}$ 对 $1\le s\le R$ 成立。本页将[近腿界](../../large-charge/nearleg.md)、[合格壳的驻留比较](../../xy-threshold/dormant/residence.md#结论)和[磁化率的连接](linkage.md)中的指数范围同时放宽。常数可随所取固定参数和温度变化。

## 奇数个标记

固定一个奇数 $m\ge3$，可任意大。先处理 (1) 的第一项。取 $x=o$，$s=r_i$，令
$$
 U_i=\sup_{s\le |a|<2s,\ |b|\ge |a|}
             \frac{s^{3/2}H_{ab}(o)}{u_{|b|}},\qquad
 Z_i=\max(1,\max_{0\le e\le i} U_e/M_e).
$$
由 $H_{ab}(o)\le G(a)G(b)$ 及[闭温带两尺度界](../../infrared/sharpness/extension.md)，每个 $Z_i$ 有限。由[反射移动远端 (3)–(5)](../../large-charge/nearleg.md#用三个独立的反射方向移动远端)，当 $D\le64s$ 时已得目标估计，$D>64s$ 时只需估计
$$
 m_{i,D}=\frac1{|E|D^3u_D}\sum_{v\in E,\ b\in E'} H_{ob}(v),
 \qquad E=\{s/8\le|v|<s/4\},\qquad E'=\{D/4\le|b|\le2D\}.
$$
具体有 $H_{ab}(o)/u_D\le C(s^{-3/2}M_i+m_{i,D})$。该移动仅用固定倍比较、三点交换及逐腿反射，不要求 $\lambda<1/2$。有界 $s$ 及零距均可直接用普通配对。

如[保留混合链质量](../../large-charge/nearleg.md#保留混合链的总质量)，以 $\mu_{ob}$ 表示第一色外腿 $o,b$ 的有限盒配对测度，除以真空配分函数，令
$$
 \nu=(D^3 u_D)^{-1}\sum_{b\in E'}\mu_{ob}.
$$
其总质量上极限有界。各点 $P_v\in[0,1/2]$ 是指定开链的接合次数除以二加上该点总接合次数的两倍，故 $\lim\int\sum_{v\in E}P_v\,d\nu=|E|m_{i,D}/8$。

在 $E$ 内取直径至多 $s/64$、互距至少 $d$ 的 $m$ 个点，$1\le d\le s/64$。置 $B_d=d^{-3/2}(s/d)^\lambda M_i$。则
$$
          \limsup_{\rm vol}\int\prod_{\ell=1}^m P_{x_\ell}\,d\nu
                                   \le C_m B_d^m Z_i .               \tag{4}
$$
说明[单个远腿的多标记估计 (4)](../../large-charge/onefar.md#固定倍率和多标记比较)所需的修改，以免使用全尺度幂律。按[有序访问](../../large-charge/orderhit.md)在指定链上交替换色，因 $m$ 为奇数，只需对
$$
                 c\left(\sum_{\ell=1}^m \sigma_\ell 2x_\ell-o-b\right),
                  \qquad \sigma_\ell=\pm1,\quad \sum_\ell\sigma_\ell=1
$$
给出 $C_m u_D B_d^m Z_i$ 上界。

* 对每个双荷选距离 $h=\lfloor c_m d\rfloor$ 的辅助点，$c_m$ 使 $U=g(h)\ge C_*(m+2)^4g(\lfloor d/2\rfloor)$，用[逐点预测](../../continuity/prediction.md#逐点的尺度比较)。有界 $d$ 可直接用普通配对及 $B_d\gtrsim_m1$，后一式用 $M_i\ge s^{-\lambda}\sqrt{k(1)}$。不同辅助偶极的积和下界为 $U^{\#\text{偶极}}/2$，因为跨中心普通二点至多为 $g(\lfloor d/2\rfloor)$，见[辅助偶极 (5)](../../large-charge/hardycharge.md)。
* 每个双荷的权取 $B_d$，普通腿各取 $\sqrt U$，唯独远端 $b$ 取 $C_m u_D Z_i/\sqrt U$。有 $\sqrt{k(\lfloor h/8\rfloor)}\lesssim_m B_d$，由 $M_i$ 的定义。普通配对的界及带辅助腿的双荷对、单个双荷最后两伙伴的界分别由[逐腿反射 (1)、(2)](../../large-charge/pointmirror.md)成立。唯一例外是最后一组伙伴含 $b$。这时另一伙伴到双荷的距离在 $[h,s]$，令其二进编号为 $e$。则所需三点至多
  $$
      C u_D r_e^{-3/2} U_e\le C_m u_D B_d Z_i
  $$
  因 $M_e\le (s/r_e)^\lambda M_i$。这一项只付一次 $Z_i$。
* 完全依所引多标记交换递推，选一枚正双荷，给它配一个同向辅助偶极，并给每枚负双荷配相反辅助偶极。从这枚正双荷交换一腿，第一份至少少一枚双荷，第二份至多两枚且有辅助腿。带两枚辅助双荷时再按同一方法交换，输出或各剩一枚双荷，或一份全是普通腿而另一份正是上述带辅助腿的一对。所有新增费用均由辅助偶极的分母消去。远端只有一个，无论各步在哪一份，都只用一次指定权。因而不需要 $\sqrt{k(d)}$ 与 $\sqrt{k(h)}$ 互相可比，也不用 $g(D)$ 作分母。

对 $b$ 求和正好给 (4)。

## 选择阶数后分格

记 $\rho=3/2+\lambda<3$，取 $m$ 大到
$$
                          m(3-\rho)>3 .
$$
在边长 $q=L^h$ 的嵌套立方格上，置 $F(q)$ 为各格 $B$ 内 $\int(\sum_{v\in E\cap B}P_v)^m d\nu$ 之和的热力学上极限。取大的固定二次幂 $L$。$F(1)\lesssim s^3$，而在 $L\le q\le s/64$ 有
$$
 F(q)\le C_m F(q/L)
         + C_{m,L}\,s^3 q^{m(3-\rho)-3} s^{m\lambda} M_i^m Z_i .
$$
确实按本格中的 $P$ 归一抽 $m$ 点，若距离小于 $q/L$ 的点对出现概率至少 $1/2$，某个直接子格占比至少 $1/(54m^2)$，否则用 (4)。取 $L$ 使 $\log_L C_m<m(3-\rho)-3$，则逐层求和到最大允许边长，得到上界 $C' s^{3m/2} M_i^m Z_i$。底层费用也由 $M_i\gtrsim s^{-\lambda}$ 计入。最上层只有固定个格，故 Hölder 给
$$
     s^{3/2}m_{i,D}\lesssim M_i Z_i^{1/m}.
$$
代回移动远端的界，在全部 $e\le i$ 取最大，得 $Z_i\le C(1+Z_i^{1/m})$，即得 (1) 第一项。对固定近端，沿无界的[磁纪录](peak.md#两个磁化率纪录之间)让外腿送远，即得第二项。此时 $g(D)\asymp u_D$，无需所有外半径都合格。

## 实际时间与正规性

由[剩余真空的振幅读数 (4)](../../xy-threshold/dormant/residence.md#从完整单臂留下的真空读取奇矩)，互异位置有
$$
 \mathbb E\prod_{\ell=1}^m T_{x_\ell}
       \le 2^{-m}\sum_{\sum\sigma_\ell=1} a_{\sum\sigma_\ell 2x_\ell-o}.
$$
这是奇数个 $\cos2\theta$ 的展开，省去项非负。对互距至少 $d$ 的标记，在固定倍厚壳上同一辅助偶极证明给 $C_{m,c,C'} B_d^m$，此时远端已送到无穷，单个远腿三点用 (1) 的 $A$ 上界，故不再有 $Z_i$。这里距离可至 $C''s$，固定倍数的增加用 $k$ 单调和 $A$ 的位置比较处理。将上述分格用于总时间，选 $m\ge p$，即得 (2)。

合格壳上 $K$ 和 $G$ 在固定倍数内互相可比于各自的轴值。用的是 $M_i$ 的固定倍控制、轴向对数凸性和[荷比 (9)](../../large-charge/pointmirror.md#利用两个横向辅助点控制荷比)。故 (1) 给 $A(v)\lesssim\sqrt{k(R)}$。反向直接应用[驻留比较 (8)–(9)](../../xy-threshold/dormant/residence.md#厚壳总时间的三次矩)，该处只需两个固定倍厚壳的上述比较、逐腿反射、六点交换及 (2) 的 $p=3$。更明确地，取 $h\ge 1$ 固定，$E=\{2hR\le|v|\le3hR\}$，$F=\{B hR\le|v|\le2B hR\}$，$B$ 充分大，令 $a_*=A(\lceil hR\rceil e_1)$。该交换给
$$
          \mathbb E T_xT_y\ge c k(R)-C a_*\sqrt{k(R)}
                  \qquad(x\in E,\ y\in F).
$$
若右侧未给出 $c k(R)/2$，已经有 $a_*\gtrsim\sqrt{k(R)}$。否则对 $Z=\sum_{E\cup F}T_x$，有 $(\mathbb E Z^2)^2\le\mathbb E Z\,\mathbb E Z^3$，结合 (2) 及 $\mathbb E Z\lesssim R^3 a_*$ 给出同一下界。取 $h>3C'$。

最后对 $l\le i$ 置 $s=r_l$，在[异根三角 (3)](three-shell.md#不同根的一次损失)取 $y=R e_1$，$x=(s/8)e_1$，用 (1) 得
$$
 g(s) A_R
    \le G(x) A(y-x)
    \le G(y-x)A(x)+H_{oy}(x)
    \le C u_R s^{-3/2}M_l .
$$
有界 $s$ 直接用 $A_R\lesssim u_R$。按壳求和，因 $\lambda<3/2$ 且 $M_l\le (R/s)^\lambda M_i$，得到 $X_s/X_R\lesssim(s/R)^{3/2-\lambda}$。任意中间半径用单调性。由[固定倍率的正规性](../../xy-threshold/record.md#纪录上的固定倍率)，得 $g(R)\asymp u_R$，完成 (3)。
