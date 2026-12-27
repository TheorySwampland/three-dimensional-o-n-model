# 外部壳窗在四阶式中的代价

**研究推导，待复核。** 三维最近邻零场铁磁单位球面，固定有限 $N\ge3$，在偶周期磁化率端点先取同温周期热力学极限 $\pi$。假设 W。这里将[光滑大窗的四阶比较](../forecast/tile.md)用于内外两个很不相同的尺度。先固定任意倍率，最后让倍率趋于无穷。常数要区分这两步。

## 归一化

写 $z=s^1+\mathrm i s^2$，$G(i,j)=\pi z_i\bar z_j$，$g_r=G(0,r e_1)$，$X_r=\sum_{Q_r}G(0,i)$，其中 $Q_r=[-r,r]^3$ 的格点盒。取 $r\to\infty$ 沿 $3/2<\rho<2$ 的宽二荷纪录。设
$$
      \zeta_i=z_i/\sqrt{g_r},\qquad
      K(i,j)=G(i,j)/g_r .
$$
$K$ 按格点求和配对。对格点权 $f$ 写 $\zeta_f=\sum f_i\zeta_i$，并记
$$
   B(f,g;h,l)=\tfrac12
    \left\{K(f,h)K(g,l)+K(f,l)K(g,h)-
                          \pi[\zeta_f\zeta_g\bar\zeta_h\bar\zeta_l]\right\},
          \qquad D(f)=B(f,f;f,f).
$$
[正交四阶型的逐对正性](../summable/average.md#两对变量的正性)在此单位下不变。记 $\Delta_s$ 为 $Q_s$ 均匀概率窗的 $D$ 除以自身 $K$ 方差平方，与所用 $g_r$ 无关。定义
$$
       W_k=\frac{X_{2^k r}/(2^k r)^3}{X_r/r^3},\qquad
       \mathscr E_r=\sum_{k\ge0} W_k\Delta_{2^k r}.
$$
有 $c2^{-3k}\le W_k\le C2^{-k}$，由盒和单调及[滑动红外界 (1)](../../continuity/endpoint.md#定理)。W 给 $\Delta_s\to0$，因非负光滑大窗可包住盒指示而方差同阶。故 $\mathscr E_r\to0$，并且
$$
   \Delta_r\le\mathscr E_r
       \lesssim_\alpha\sup_{s\ge r}(r/s)^\alpha\Delta_s
                                    \qquad(0\le\alpha<1).
                                                                    \tag{1}
$$

## 两条腿都在外部

取固定 $C_0$。$b$ 是任意非负格点权，支在 $Q_{C_0r}$，逐点至多 $C_0/r^3$。另取 $K_*=2^k\ge 8(C_0+1)$，令 $R=K_*r$。$h$ 是非负格点权，支在 $Q_{R/2}$，逐点至多 $C_0/R^3$。则
$$
 \boxed{\qquad
       D(h)\lesssim W_k^2\Delta_R,\qquad
       B(h,h;b,b)\lesssim W_k\Delta_R+o_k(\mathscr E_r).
      \qquad}                                                       \tag{2}
$$
显式常数与 $k$ 无关，$o_k$ 是每个固定 $k$ 先送 $r\to\infty$。不要求 $R$ 为纪录。

第一式由非负同窗的单调性及 $K$ 单位的均匀盒方差 $\asymp W_k$。这里用了[内端普通增长](../twoplane/regular.md#结论)及 $X_{R/2}\asymp X_R$。另外 $D(b)\lesssim_{C_0}\mathscr E_r$，把 $b$ 放入固定倍数的二进盒即可。

令 $a$ 为固定光滑非负密度以 $R$ 缩放的格点窗，内支于 $Q_R$ 且在 $Q_{R/2}$ 至少为 $C_0/R^3$。保留 $K$ 单位，则
$$
  B(a,a;a,b)\lesssim W_k^2\Delta_R,\qquad
      \inf_{\operatorname{supp}b} K a\gtrsim W_k,\qquad
                      \|K b\|_\infty\lesssim1 .                   \tag{3}
$$
第一式用[移动一枚格点等于反向移动三张光滑窗](../forecast/tile.md#把单腿的格差移到光滑窗)。具体地，$u_i=B(a,a;a,e_i)$ 的每个固定阶格差在 $Q_R$ 归一格点测度下的一次范数至多 $C_\alpha R^{-|\alpha|}W_k^2\Delta_R$。因为先把格差移到三张 $a$，各格差由均匀盒窗乘相应 $R^{-1}$ 幂支配，对第四腿作任意有号测试只用均匀盒的四点差。逐轴用一维格点估计给最大模上界。后两式分别保留 $R/4$ 邻域及用[轴值和比较 (6)](../../large-charge/tensorhardy.md#轴值和与盒内和)估计 $C_0r$ 级平移盒。

现在只在固定 $k$ 的大盒上用[有误差的两次横向比较](../forecast/tile.md#让精度随窗口增长)。令
$L=\sup_{\operatorname{supp}b} K b/K a\lesssim W_k^{-1}$，
可直接取一个 $C/W_k$ 的上界代替 $L$。以 $a,b/L$ 作该处两列，得到
$$
           B(a,a;b,b)\le C L\, B(a,a;a,b)+o_k(\mathscr E_r).
$$
说明这里的尺度。大盒为固定的 $K_*$ 倍内盒，故可直接在 $r$ 的主窗理论中扩大固定盒。两张报告的精度和各窗的逐格模界可依赖 $k$。大盒主列亏损四次根的四次方 $\asymp_k \Delta_R\lesssim_k\mathscr E_r$，故额外幂的误差在恢复单位后为 $o_k(\mathscr E_r)$。主项的 $C$ 则只来自[两个数值参数的吸收](../forecast/four.md#同一精度的两种起点)，与 $k$ 无关。结合 (3) 及 $0\le h\le a$ 给出 (2)。

## 外壳的选取

取共同子列使
$$
             d_k=\lim_r W_k\Delta_{2^k r}/\mathscr E_r
$$
对全部固定 $k$ 存在。由 Fatou，$\sum_k d_k\le1$。取一份固定非负光滑概率密度 $\varphi$，支在欧氏环 $1/8<|x|_2<1/4$，令 $h_k$ 是按 $2^k r$ 缩放、用格胞积分取得的概率窗。用以下次序选取任意固定数目 $l$ 个壳。选 $k_1<\cdots<k_l$，让 $k_1$ 及各相邻差趋于无穷；**每一份所选指标先固定再送 $r$**。按 (2)，
$$
   \limsup_r \frac{D(h_{k_i})+B(h_{k_i},h_{k_i};b,b)}
                           {\mathscr E_r}
                   \lesssim d_{k_i}.
$$
对两枚壳 $i<j$ 的 $B(h_{k_i},h_{k_i};h_{k_j},h_{k_j})$ 也有 $C d_{k_j}$ 界。上面 (3) 首项只用 $b$ 的质量，且 $K h_{k_i}\lesssim W_{k_i}\lesssim1$，因此此处同一个 $C$ 可用。

在下列公式中，各个内窗都满足 $b$ 的条件，允许取不同的窗。令 $W$ 为另一枚非负格点权，可以伸到任意远处，满足
$$
               K(W,e_i)=1+o(1)\quad (i\in Q_{C r})
                       \quad\text{每个固定 }C\text{ 一致}.          \tag{4}
$$
于是有
$$
 \boxed{\begin{aligned}
        B(f,g;h,l)&=o(\mathscr E_r),\\
        B(W,f;g,h)&=o(\sqrt{\mathscr E_r})
 \end{aligned}}                                                     \tag{5}
$$
只要第一行四枚局部窗、第二行三枚局部窗中至少有一枚为所选的壳窗，其余为内窗或壳窗。这里的 $o$ 指先按上述子列送 $r$，再送壳指标。确实，第一行取四次方，用逐对 Cauchy 控制为四项 $B(x,x;y,y)$ 之积，至少一项刚证明是小量。第二行取平方上控为
$$
              B(W,W;g,h) B(f,f;g,h).
$$
第一项至多 $K(W,g)K(W,h)=O(1)$。第二项直接用第一行。没有要求 $K(W,W)$ 有界。
