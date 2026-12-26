# 只恢复行列式极向量时的热信号

**条件定理，研究推导待复核。** 取一条[磁共形子列 M](template.md)，$1/2<\Delta<1$，标准柱曲率一致有界，及[实际温变的共同条件](rigidity.md)，包括 $v_s/v_R\le C (R/s)^{\Delta_*}$，$1/2<\Delta_*<1$，$d_0<2$。假设在这条列上原流的一次纯磁压缩为维二极向量初级，且原流在纯磁空间投影取等。特别可用[一次精度的行列式极向量检验](precision.md#只检验第一分量)。不加 $B>0$ 或热标的纯磁投影取等。

则
$$
   \boxed{\quad
       Y\ne0\quad\Longleftrightarrow\quad
        [Y\Phi\Phi]\not\equiv0\quad\Longleftrightarrow\quad
           [Yjj]\not\equiv0 .\quad}                                \tag{1}
$$
$Y$ 为临界中心化的单键热标，非零可用任一固定正镜距反射平方。[所有实际剂量的热信号](../thermal/signal.md)给等价的原格判据，例如沿本列有 $h(R)\ge c_*p_R$ 即足够。于是两类二点同时有[均匀升温严格性](monotonicity.md)。这包括原格足够大时任一剂量紧段上正比于剂量差的下界。另一方面，原流的纯磁取等本身给[实际升温列的可见质量等式](purity.md)，无需热信号非零。没有在这里识别全部热标的纯磁表示，也未证明任意正剂量一定有正质量。

## 在同一列上做一次正场屏蔽

只需[有限带配准](../../../ising-to-o-n/work/xy-cft/smoothing/remainder.md#把有限能带一次配准)、[一片原流的屏蔽](../../../ising-to-o-n/work/xy-cft/smoothing/wall.md)及[有限自由环的改动](../../../ising-to-o-n/work/xy-cft/stress/press.md#一项零场充分条件)。给出仅使用同一条列的核对，避免把一处格距的原流取等当成全列一致取等。

在格距 $a\downarrow0$ 上取 $R=\lfloor u/a\rfloor$，$u>0$ 小且固定，使镜像第二点在 $Q_{128R}$ 之外有固定物理余隙。写 $a_l^2=E[s_0^1s_{l e_1}^1]$。每个固定正比例 $l/R\to c$ 均有
$$
               a_l z(a)\to(cu)^{-\Delta},\qquad
                           v_l/a_l\to C_\Delta>0 ,
$$
分别用 M 的正距核及二点盒和。$C_\Delta$ 与 $c$ 无关。按原流三点，$B_J>0$，所以磁四点不可能是 Wick 配对和。否则异色反对称面对称点对的反射范数为 $O(h)$，乘流模板的 $h^{2\Delta-2}$ 趋零，违反 $B_J>0$。

取原格中间正场 $t/(R^3 a_R)$。先固定大整数 $N,M$ 和小常数 $\eta>0$，采用[有场和空白交替](../../../ising-to-o-n/work/xy-cft/smoothing/wall.md#有场和空白交替)的 $s=\lfloor R/N\rfloor,r=\lfloor\eta s/M\rfloor,L=Mr$。以下常数可独立于 $N,M$ 选取，极限总是先送 $a$，后改变 $N,M$。

* 在零场中，$r$ 相当于固定物理宽度，用 $a_r$ 归一的磁腿及 $r^2$ 归一的流仍给同一磁及维二流理论，只需把已有极限作一次固定伸缩。故[有限带配准 (4)](../../../ising-to-o-n/work/xy-cft/smoothing/remainder.md#把有限能带一次配准)在每个这样的比例可用同一组磁多项式，取任意固定精度幂 $k>6-4\Delta$。原流已经纯磁，距 $m r$ 的单镜误差上极限至多 $C_k m^{-k}$，$m$ 在 $[8A,M]$，$A$ 是模板支撑常数。对各固定 $M$ 用紧段一致收敛。于是[空带误差 (6)](../../../ising-to-o-n/work/xy-cft/smoothing/wall.md#单镜余量的用途)仍为 $C_k M^{-k}$，因为单镜到整壳只在上述范围内取最大值。
* 说明[体窗横向 Harnack (5)](../../../ising-to-o-n/work/xy-cft/channel/harnack.md#有削弱时留下好点)的统一输入。每个所用边长 $l=64L$ 只占固定物理比例。盒内零场二点在 $a_l^2$ 单位的下界来自正距收敛及轴向比较。上界至多 $C(l/(1+|i-j|))^{2\Delta_*}$，由盒和、轴向比较、磁尺度界和 $v_l/a_l$ 的上式。故体窗的行和及四次迹一致有界，按[四步卷积](../../../ising-to-o-n/work/xy-cft/arm/power.md#每个小窗上的输入)只要 $2\Delta_*<9/4$。同色四阶亏损对每个固定比例窗有统一正下界，因互离核解析、逐点非负且非恒零，限制到分离紧集即可，正如[体窗比较](../../../ising-to-o-n/work/xy-cft/channel/harnack.md#三维应用)。归一后各个固定比例都使用同一极限理论。小盒离内外切口有 $cR$ 格步的间隔，[带内洞的误差](../../../ising-to-o-n/work/xy-cft/stress/press.md#一项零场充分条件)为 $O(a_R^2)$，因而 $N$ 大时全盒可用。纵磁化至多 $C a_s$ 由[自然剂量上界 (4)](../../../ising-to-o-n/work/xy-cft/smoothing/bias.md#计数触及小盒的开路)，先令 $\eta$ 足够小使其小于当地单位 $a_l$ 的所需倍数。
* [两色奇磁多项式 (5)](../../../ising-to-o-n/work/xy-cft/smoothing/wall.md#两色奇的磁多项式)只需盒均值、零场行和及 $a_s/a_r$，故与上述 Harnack 求和给[原式 (8)](../../../ising-to-o-n/work/xy-cft/smoothing/wall.md#求和)的同一上界
  $$
                    C_k(N^{-1}M^{2-2\Delta}+N^2M^{2-k})
  $$
  当 $t\ge 2 N^{3-\Delta}$。有限自由环的两端压强由相同横向核控制，全部删边与增场步骤在该环上做，未用横向二点对普通边的增边性。

取 $M$ 约为 $N^\kappa$，$2/(k-2)<\kappa<1/(2-2\Delta)$，送 $N\to\infty$，得到[有限环压强检验](pressure.md#正场屏蔽无需内部反射偶性)。这一段不需应力，亦未对任意稀疏中间尺度宣称原流取等。

## 从热热二点到两种见证

若 $[Y\Phi\Phi]$ 全零，[温变刚性](rigidity.md)使 $Y$ 与所有磁场在任意时序交换。平移纯磁词，正负谱只能留真空。因此 $[Y F]=0$ 及 $[Y Y' F]=[Y Y'][F]$ 对任意互离磁词成立，$Y'$ 取实际镜像。由上节及[内外端的换权估计](pressure.md#正场屏蔽无需内部反射偶性)，镜像平方为零。这里最后的成对检验只需这两种配对、热标的一阶预测及柱曲率，不用通量理论。故 $Y=0$。若 $[Yjj]$ 全零，[一条光锥上的导数反演](strip.md)先给 $[Y\Phi\Phi]$ 全零。反向若 $Y=0$，两种互离三点显然都为零。这证明 (1)。
