# 厚方环内的奇通量有正概率

**研究推导，待复核。** 三维最近邻零场 XY。从磁化率起点 $\beta_\chi$ 开始，在同一批正下密度的二进尺度上，自由边界的厚方环有统一正概率绕孔奇数次。证明先沿直角走廊接通两张相对的二维小片。反复使用有限子图的反射正性，使各步均保留同一尺度的点积量级。

## 结论和输入

记自由全格点积为 $G$，$g(n)=G(ne_1)$。取参考逆温度 $\beta=\beta_\chi$，此时 $m_*(\beta)=0$。令 $\alpha=7/4$，有
$$
                 M_R:=\max_{2^j\le R,\ j\ge0} 2^{\alpha j}g(2^j)
                        \ge c R^{1/4}\qquad(R\text{ 二进}).
                                                                    \tag{1}
$$
确实由[圆周模型的折叠下界 (2)](../../../ising-to-o-n/work/os/reflection.md#核心尺度关系)，$R g(R)\sum_{j=1}^R j g(j)\ge c$。按二进壳求和，左侧至多 $C M_R^2 R^{3-2\alpha}$。由轴值不增，每次纪录最多将旧值乘 $2^\alpha$，所以新纪录在二进指标中有正下密度。这个选法也可参看[磁纪录](../../../ising-to-o-n/work/ward/density.md#磁纪录)。

固定一个厚度比例 $0<\tau\le1$。在坐标 $(a,b,z)$ 上取自由诱导子图
$$
         V_r=\{2r\le\max(|a|,|b|)\le6r,\ |z|\le\tau r\}\subset\mathbb Z^3.
$$
取真空有向 Taylor 流，记 $W$ 为从 $b=0$ 到 $b=1$、$a<0$ 的所有穿边上净流之和。这是绕孔的代数圈数，正向由所取切口固定。则有 $c>0$ 和正下密度的二进尺度列 $r$，对该列上每个 $r$ 及任意 $\beta'\ge\beta_\chi$，
$$
 \boxed{\qquad
      \Pr_{V_r,\beta'}(W\ {\rm 奇})\ge c,\qquad
      -\log\frac{Z_{V_r,\beta'}(\pi\mathbf1_{\rm 切口})}
                    {Z_{V_r,\beta'}(0)}\ge 2c .
 \qquad}                                                             \tag{2}
$$
常数可依赖参考温度和 $\tau$。取相同尺度时还可同时平移、调换三个坐标和增加任意键。增加键时相位只须在原环上保持同一规范类，此时第二式仍成立，第一式相应读整图上的反号集。

## 镜面小片的规范

取 $n=2^j$ 使 $n^\alpha g(n)$ 在至今的二进半径中取最大值，由 (1) 有无界多项。由[轴向压缩](../../../ising-to-o-n/work/infrared/scale.md#自由态与两个方向的反射)，
$$
             g(|v|_1)\le G(v)\le g(|v|_\infty).
$$
所以对任意坐标平面上半边长 $n/16$ 的实心格方片 $F$，记
$$
 Z_F=|F|^{-1}\sum_{v\in F}e^{\mathrm i\theta_v},\qquad
          C_D(F,H)=\langle Z_F\overline{Z_H}\rangle_D
$$
为自由子图 $D$ 中的读数，有
$$
          C_D(F,F)\le C_\alpha g(n),\qquad
          |C_D(F,H)|\le C_\alpha g(n)                                  \tag{3}
$$
对任意两张这样的片成立。事实上可先放大到全格。方片内距固定点在 $[s,2s)$ 的点数至多 $Cs^2$，按二进 $s\le n$ 求和，用 $g(s)\le(n/s)^\alpha g(n)$ 和 $\alpha<2$ 即得首式。同点项用 $g(n)\gtrsim n^{-\alpha}$。次式用 Cauchy。

以下取一个充分大的固定二次幂 $K$，$r=Kn$。令 $F_j$ 的中心为 $(-3r,jn/4,0)$，平面为 $b=jn/4$，两边沿 $a,z$。令 $D_j$ 为以下自由长方盒
$$
           |a+3r|\le r/2,\qquad -r/2\le b\le jn/4+r/2,
                    \qquad |z|\le\tau r .
$$
则
$$
                         C_{D_1}(F_0,F_1)\ge g(n)/2.                 \tag{4}
$$
全格下界由两片间任意点对的一范数距离不超过 $n$ 得到。截去六面外部的损失至多 $6g(\lfloor c_\tau r\rfloor)$。具体地，在全格普通开迹上记第一次触及各面之一，触及给定面的质量由[混合触面界 (1)](../../../ising-to-o-n/work/embedding/association/probe-mirror.md#混合界)以另一端点的镜像点积控制。只保留未触面开迹，删去外部使它们的权不减，见[自由盒截断](../solid/bypass.md)中对开迹余图配分比的比较。每个镜像点对有至少 $c_\tau r$ 的坐标距离。由[轴值尺度比较 (6)](../../../ising-to-o-n/work/continuity/prediction.md#逐点的尺度比较)取 $K$ 足够大即得 (4)。

## 用有限子图反射通过直角

若 $D$ 为关于坐标整面或面对角整面 $\vartheta$ 对称的诱导子图，$F,B$ 同在闭半侧，则反射正性给
$$
       |C_D(F,\vartheta B)|^2
                 \le C_D(F,\vartheta F)\, C_D(B,\vartheta B).
                                                                    \tag{5}
$$
两半给定镜面后独立同律，故只需 Cauchy。以下总将 (5) 用作第一个对角项的下界，另一个用 (3)。

* 直段取 $j=2,\ldots,20K$，在 $D_j$ 关于 $b=jn/8$ 反射，$F=F_0,B=F_1$。于是 $\vartheta F=F_j,\ \vartheta B=F_{j-1}$，其中 $F_1$ 可以在镜面上。由 $D_{j-1}\subset D_j$ 及普通点积的 Ginibre 单调性，
$$
       C_{D_j}(F_0,F_j)
               \ge \frac{C_{D_{j-1}}(F_0,F_{j-1})^2}{C_\alpha g(n)} .
$$
从 (4) 迭代固定有限次即得 $C_{D_{20K}}(F_0,F_{20K})\ge c_K g(n)$。这里只要求 $c_K>0$。

* 转角取 $\vartheta(a,b,z)=(r-b,r-a,z)$，关于 $a+b=r$ 反射。取 $D'$ 为 $D_{20K}$ 与其镜像之并的诱导图。$F_{20K}$ 中心为 $(-3r,5r,0)$，整片位于镜面远侧。令 $F=F_0,B=\vartheta F_{20K}$，于是 (5) 给出 $C_{D'}(F_0,\vartheta F_0)\ge c'_K g(n)$。新片 $\vartheta F_0$ 的中心为 $(r,4r,0)$，位于 $a=r$。

* 最后取 $\sigma(a,b,z)=(-a,b,z)$，在 $D'$ 与 $\sigma D'$ 之并的诱导图使用 (5)，取 $F=F_0,B=\sigma\vartheta F_0$。这张图完全包含在 $V_r$ 中，因为原直段在 $|a+3r|\le r/2$，转角镜像段在 $|b-4r|\le r/2$，全部坐标也满足外界限制。因此
$$
                       C_{V_r}(F_0,\sigma F_0)\ge c''_K g(n).          \tag{6}
$$

三个步骤都只对当前对称子图作反射，然后才加边。特别没有在已经失去相应对称性的整个环中移动镜面。

## 奇偶分解

以 $b=0$ 为镜面，将面内的每条键平分给上下两半。固定面上的角 $\varphi$，令 $h(\varphi)$ 为上半的角积分，包括相应的一半面内作用。取 $P$ 为面上 $a<0$ 的全部角加 $\pi$，面内左右两部分互不相连。于是
$$
           Z(0)=\|h\|_2^2,\qquad
           Z(\pi\mathbf1_{\rm 切口})=\langle h,Ph\rangle .
$$
令 $h_\pm=(h\pm Ph)/2$。特征函数给出
$$
     \Pr(W\ {\rm 奇})=\frac{1-\langle h,Ph\rangle/\|h\|_2^2}{2}
                     =\frac{\|h_-\|_2^2}{\|h\|_2^2}.
$$
置 $O=Z_{F_0}\overline{Z_{\sigma F_0}}$，有 $PO=-O$。故
$$
 |\langle O\rangle|^2
      \le 4\,\frac{\|h_-\|_2^2}{\|h\|_2^2}
          \frac{\int |O|^2 h_+^2}{\|h\|_2^2}
      \le 4\Pr(W\ {\rm 奇})\,\langle |O|^2\rangle .
$$
第二步用 $|O|^2$ 对 $P$ 不变。普通[四腿配对](../solid/vacancy.md#单条路径的剩余权)与 (3) 给 $\langle |O|^2\rangle\le 2C_\alpha^2g(n)^2$。故由 (6) 得到参考温度的奇数概率下界。最后 $Z(\pi\mathbf1_{\rm 切口})/Z(0)>0$，其负对数按[相位单调性](../../../ising-to-o-n/work/lee/phase/rayleigh.md#任意偏移的比较)随任一键强不减。这给出 (2) 的全部结论。

## 任意绕角

把 $P$ 改为左侧整体转角 $t$ 所得的 $P_t$。仍有 $Z(t\mathbf1_{\rm 切口})=\langle h,P_t h\rangle$，且 $P_t O=e^{\mathrm i t}O$。对 $\int O(h^2-(P_t h)^2)$ 用 Cauchy，分开差与和，得
$$
   |1-e^{\mathrm i t}|^2|\langle O\rangle|^2
    \le 8\left(1-\frac{Z(t\mathbf1_{\rm 切口})}{Z(0)}\right)
            \langle |O|^2\rangle .
$$
故相同尺度、所有 $\beta'\ge\beta_\chi$ 都有
$$
               0<\mathbb E e^{\mathrm i t W}
                      \le \exp[-c(1-\cos t)] .                       \tag{7}
$$
若在更大图中给定环外净数，环内带有确定边界荷，原切口净数特征函数的**模**仍有同一上界，由[带荷相位比较](common.md#任意子图上的同一规范类)即可。特别对 $m$ 个互不共点的同尺度环，先给定其余所有净数，则各环内部独立，切口净数之和的任一整数点质量均至多 $C/\sqrt m$，将 (7) 的乘积做 Fourier 反演即得。
