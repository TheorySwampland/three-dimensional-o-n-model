# 真实弱桥上互换两支以后，另一处的响应保持不变

**研究推导，待复核。** 沿用[带权的真实三荷响应](../harmonic/nativestop.md#假设和结论)的三维最近邻零场球面、$N=3,4$、偶周期磁化率端点同温周期热力学极限、W、宽二荷纪录、严格向外幂、当前有效图 $q$ 及输入 H、M。不取该文的 S。以下只在普通终窗 $f$ 和两座小盒 $X,Y$ 的第一坐标彼此有固定正间隙时读取。$V_q(W,f)=1$，$m=s^3b_s$，$\gamma=\sqrt{k_s}/(\sqrt3 b_s)$，$\chi_i$ 为[三根行的折扣](../harmonic/nativeweak.md#结论)。

## 另一处真实位置上的新响应

写 $\nu=\mu^q_{W,f}$，弱桥为 $\Gamma$，末图为 $p$，$H_i=V_p(i,f)$。在 $i\in sX$ 的一个时间上，从末图另开一支 $A:i\to f$。写 $p'=p-T^A$。在 $j\in sY$ 上有
$$
  \boxed{\qquad
    \mathbb E_\nu
       \sum_{i,j}\frac{\chi_i\chi_j T_i T_j}{m^2\gamma^2}
          \int |V_{p'}(j,f)-H_j|\,d\mu^p_{i,f}(A)
                                           \longrightarrow0 .
      \qquad}                                                       \tag{1}
$$
$T_i,T_j$ 均为原弱桥的原始时间。故在乘入有界筛选后仍可替换，即使筛选要读 $A$ 的全部格点步列与停留时间。只知道两臂的**总质量**可替换时不能直接这样做。

### 在末图上的相对误差

固定一张有限图 $p$，记 $D_p=V_p(f,f)^2-\langle X_f^4\rangle_p/3$，$X$ 为一根实轴乘 $\sqrt2$。令 $\mathbb E_i$ 是 $\mu^p_{i,f}$ 除以 $H_i$ 后的期望，$H_iH_j>0$，置
$$
       Y=\frac{V_{p'}(j,f)}{H_j},\qquad
                  C=\frac{V_p(i,j)}{H_iH_j}.
$$
在 $V_p(f,f)$ 具有固定正上下界时，对任意固定 $L\ge1$，
$$
  \mathbb E_i |Y-1|
       \le \frac{C_0}{L}\sqrt C
                    +o_{D_p\to0;L}(1) .                            \tag{2}
$$
这里 $C_0$ 与 $L,i,j$ 无关，末项也不依赖 $C$。所有图另有 $\mathbb E_i|Y-1|\le2$，因为 $\mathbb E_i Y\le1$ 由[同一负窗的两臂上界](../fock/prong.md#末图上两条非弱续臂)成立。若一枚 $H$ 为零，则 (1) 的相应内积分为零。

为证 (2)，将 $f$ 除以 $\sqrt{V_p(f,f)}$，于是方差一，$C$ 至多改变固定倍。令 $R_L$ 为两图的实场配分比的商，新图在上，场为 $L X_f$。以 $K,K'$ 表该场下两图的横向二点。由[带场行的亲和度](../arrival/linear.md#一根弱腿的两场亲和度)在[弱起点的一般探针式](../overlap/relative.md#旧桥的起窗也任意弱)中取一枚真点 $j$，
$$
   \mathbb E_i R_L
          \left|\frac{K'(j,f)-K(j,f)}{H_j}\right|^2
      \le \frac{2 K(i,j)}{L^2 H_i H_j}
      \le \frac{2 C}{L^2}.
$$
末步以横向轴放在圆周，实场在补块，按两块振幅格条件去场。由[亲和度 (5) 及末图亏损 (6)](../arrival/linear.md#压住方差尾及余图亏损)，固定 $L$ 时 $R_L\to1$、$D_{p'}\to0$ 依 $\mathbb E_i$ 概率，界与 $i$ 无关。由[一根弱腿的谱表示](../overlap/relative.md#先不追求小量)，
$$
        1\ge K(j,f)/H_j\ge (1+L^2\sqrt{D_p}/2)^{-1},
                         \qquad K'(j,f)/H_j\le Y .
$$
故在 $R_L\ge1/2$ 上用上式和 Cauchy，另一侧直接取一，得到
$\mathbb E_i(1-Y)_+\le 2\sqrt C/L+o(1)$。因 $\mathbb E_i Y\le1$ 即得 (2)。只用负部，无须给坏图上可能很大的正部单独取矩。

按 (1) 中的权再乘 $H_iH_j$ 作基准测度，其总质量有界，且坏图 $V_p(f,f)$ 越出固定正上下界或 $D_p$ 超过固定正数的质量趋零，由[弱端桥的末态 (3)](../arrival/linear.md#结论)及 M。此基准测度上 $C$ 的一次积分有界，正是[单桥上分离的真三荷弦 (5)](../harmonic/nativeclock.md#一条桥的弦与两次单独响应)。故先用 (2)，再送 $L\to\infty$，证明 (1)。

## 给出第一条整路与第一枚切口

在 $q$ 下另取 $\Pi$ 为共表两桥 $\Gamma:W\to f$、$\Gamma':f\to f$ 的未归一测度。写 $p_*$ 为两桥末图，$t,u$ 为两条路各自除以 $m$ 的时间，$i=I_t,j=I'_u$。将[桥间的弦 (1)](../harmonic/nativestop.md#假设和结论)保留两个实际切口，得到
$$
       d\Xi=\mathbf1_{sX}(i)\mathbf1_{sY}(j)
          \frac{\chi_i\chi_j V_{p_*}(i,j)}{\gamma^2}\,
                                            d\Pi\,dt\,du .
$$
在一条弱桥上写
$$
           dR_X(t)=\mathbf1_{sX}(I_t)
                   \frac{\chi_{I_t}V_p(I_t,f)}\gamma\,dt
$$
及同样的 $R_Y$。令 $\Delta$ 是 $d\nu(\Gamma)dR_X(t)$，$A$ 在给定 $\Gamma,t$ 后按 $\mu^p_{i,f}/H_i$ 取概率。记 $\widetilde\Gamma=\Gamma_{<t} A$。对任意 $|J|\le1$ 有
$$
 \boxed{\quad
     \int J(\Gamma,t)\,d\Xi
      =\int d\Delta(\Gamma,t)\,
            R_Y^\Gamma((t,\infty))\,
                       \mathbb E_i J(\widetilde\Gamma,t)+o(1).
       \quad}                                                       \tag{3}
$$
误差对 $J$ 一致。特别若 $(\Gamma,t)$ 的事件 $E$ 依 $\Delta$ 趋于零，则 $\Xi(E)\to0$。若只看 $\Gamma$，原路律 $\nu$ 的小集在 $\Xi$ 中同样消失。因此 $\mathbb E_\Pi[S_{XY}\mid\Gamma]$ 在 $\Pi$ 下统一可积。

确实，按[两路卸段 (2)](../fock/prong.md#在两路之间接弦)，从 $W$ 到 $i$ 后沿弦至 $j$，再沿第二路余段至 $f$，写作新的 $\Gamma$。原第一路的后段就是 $A$，与第二路倒走的前段一起在 $p$ 中读取。先积掉第二路倒走的前段，只留它的质量 $V_{p'}(j,f)$。还余的测试正是 $J(\widetilde\Gamma,t)$。在新主路上 $j$ 是 $t$ 以后的切口，故 (1) 允许把前述质量换为 $H_j$，随后便是 (3)。

按[三支的换臂](../fock/graft.md#一处真正的三臂接点)，$\Delta\,d\mathbb P_i(A)$ 对互换 $A$ 和 $t$ 后的旧支保持不变，因折扣只读位置，故 $(\widetilde\Gamma,t)$ 的边缘为 $\Delta$。在 (3) 截断 $R_Y$ 再去掉截断，所用尾界为 $\mathbb E_\nu [R_X R_Y\mathbf1_{\{R_Y>M\}}]$，由 M 趋零。只看 $\Gamma$ 时另用 $R_X$ 的一致可积性。最后 $\Pi$ 的第一路边缘为 $V_p(f,f)\,d\nu$，其中方差依概率趋于正数，所以同样适用。

由 M 和[时间位置式 (3)](../harmonic/nativestop.md#空间等式确定带权时间的位置)，若 $J_s(\Gamma)$ 为只按第一条路选出的第一坐标区间，长度一致趋零，则
$$
                \Xi\{i_1/s\in J_s(\Gamma)\}\longrightarrow0.
                                                                    \tag{4}
$$
事实上 $R_X$ 的任意聚点的高度边缘无原子，故该区间中的质量依概率趋零，先用 M 再用 (3)。这一步限制了可能发生的集中，尚未排除根据两条路同时选出的窄区间。
