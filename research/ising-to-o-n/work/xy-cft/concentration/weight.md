# 只在小端翻号的正磁指数比较

**研究推导，待复核。** [四个翻号](flip.md)适用于两端的任意光滑读数。若大端只用固定磁余弦，则不必在大端寻找翻号。小端和大端各用一个**正指数**作上盖，二者的奇部配对已有严格超过二的幂次。下面保留这两个指数测不到的相对余量。此处大端可含整个小端。

## 两个完整盒

取三维最近邻零场自由 XY 在 $\beta_\chi$ 的一个标度协变磁场极限，协方差 $\delta_{ab}|x-y|^{-q}$，$1<q=2\Delta<2$，无接触项。以格距 $a$、正场单位 $z_a$ 的同一收敛列作下列检验。取以原点为心的大对称自由盒，沿第一坐标的零面折叠。使用[给定开闭边与绝对值后的线性空间](flip.md#同一张符号表) $G$，折后坐标 $Z_\ell=a_\ell\chi_{\alpha_\ell}$，以及和类、差类的整体翻号 $u,v$。空间镜面反射即 $v$。在两种翻号下均为奇的字符称为所用奇部。

令 $Q_r=[-r,r]^3$，取 $0<s<1/8$。小端 $A$ 为 $Q_s$ 折后所有 $U^1,V^2$ 坐标，大端 $B$ 为 $Q_4$ 折后**全部四种**坐标。面上只取实际存在的坐标。令
$$
  t_A=a^3 z_a s^{\Delta-3},\qquad t_B=a^3 z_a,\qquad
  R_P=\sum_{\ell\in P}t_P Z_\ell,\qquad
  p_P(\gamma)=E_G[\chi_\gamma e^{R_P}],\quad P=A,B .
$$
这里 $E_G$ 只在给定表 $\mathcal C$ 上对均匀符号积分。各 $p_P(\gamma)\ge0$，在 $P$ 中标签字符所张成的空间上严格为正。展开每个指数为 $\cosh(t_Pa_\ell)+\chi_{\alpha_\ell}\sinh(t_Pa_\ell)$ 即得，零振幅标签可先丢掉。记
$$
 \Omega_s=\{\gamma\in\operatorname{span}(\alpha_\ell:\ell\in A):
                         \gamma(u)=\gamma(v)=1\}.
$$
使用 $\overline E$ 表示先令自由盒耗尽再沿格距列取上极限，两步均可取上极限。则
$$
 \boxed{\qquad
   \overline E\sum_{\gamma\in\Omega_s} p_A(\gamma)p_B(\gamma)
                     \le C s^{q+1}.
 \qquad}                                                            \tag{1}
$$
确实，左侧的被积函数是两个指数取所用奇部后的条件内积。$R_A$ 恰为负半盒的第一色磁窗，$R_B$ 为原图两个颜色、固定盒内有界权的磁窗之和。取奇部等于先对共同内部反号取偶，再对镜像取奇。未给定 $\mathcal C$ 时所得内积由单色[两镜面估计](point.md#逐点结论)控制。具体地，展开两端指数，在小端用归一盒积分，折叠 Wick 核 $W_k^*$ 的一阶积分至多 $C^k\sqrt{k!}$，故每个 $k,m$ 阶项除指数阶乘后至多
$$
                \frac{C^{k+m}}{\sqrt{k!m!}}s^{q+1}.
$$
可先固定 $s$，由固定磁窗的 Wick 界和二点收敛得到一切实指数矩的一致上界，传到极限后求和。面上权的选择不影响无接触极限。

## 小端单个字符的代价

允许小端读任意有限维实向量
$$
      L=\sum_{\ell\in A} c_\ell Z_\ell,\qquad |c_\ell|\le t_A,
$$
以及 $H=h(L)$，其中 $h$ 关于整体反号为偶，$\|\nabla^2 h\|_{\rm op}\le L_h$。大端读任意
$$
       F=\cos\left(\sum_{\ell\in B} b_\ell Z_\ell\right),\qquad
                         |b_\ell|\le t_B .
$$
系数允许零值。按 $\cos,\sin$ 展开每枚标签的复指数，$|\cos x|\le\cosh x$、$|\sin x|\le\sinh |x|$，所以 $|\widehat F(\gamma)|\le p_B(\gamma)$。

对 $\gamma\in\Omega_s$，取分别只翻小端和类、差类的 $g_U,g_V\in G$，要求 $\gamma(g_U)=\gamma(g_V)=1$。这里对小端以外的作用不加限制。写
$$
  W_j(g)=\left\|\sum_{\ell\in A:\,\alpha_\ell(g)=1}
                              t_A Z_\ell\right\|_{L^4(G)},\qquad
  K(\gamma)=\min_{g_U,g_V} W_U(g_U) W_V(g_V).
$$
极小集非空，因为可取 $u,v$。对 $H^-=(H-H\circ M)/2$，由[双差分](flip.md#四个翻号的费用)有
$$
                 |\widehat {H^-}(\gamma)|\le L_h K(\gamma).          \tag{2}
$$
于是任取 $0<\epsilon<q-1$，只把下列字符留在待估集合
$$
              D_s=\{\gamma\in\Omega_s:K(\gamma)>s^{-\epsilon}p_A(\gamma)\}.
$$
其余字符的**全部**配对代价由 (1) 得 $C L_h s^{q+1-\epsilon}$。在此无需存在某个只有两枚标签的代表，只要 $e^{R_A}$ 对该字符的权足够即可。

## 余量的三个读法

第一个充分条件为存在 $\eta>0$，使
$$
 \boxed{\qquad
     \overline E\sum_{\gamma\in D_s}p_B(\gamma)^2\le C s^{4+2\eta}.
 \qquad}                                                             \tag{3}
$$
若 $|h|\le H_0$，则余下配对由 Parseval 及 Cauchy 至多付 $C H_0 s^{2+\eta}$。尤其
$$
     \limsup |E[H^- F]|
           \le C\big(L_h s^{q+1-\epsilon} + H_0 s^{2+\eta}\big),        \tag{4}
$$
上极限采用前述次序。$L_h,H_0$ 只需在每个给定 $s$ 上有界。

可将 (3) 换成以下两项之一，右侧各只需 $C s^{2+\eta}$，此时 (4) 中 $H_0$ 换为 $L_h$。

* 单独估计每个字符，用 $\overline E\sum_{\gamma\in D_s} K(\gamma)p_B(\gamma)$。
* 先把 $D_s$ 分组，每组同时使用能检测组内全部字符的一对翻号。取
  $$
   \overline E\inf\sum_{T}
       W_U(g_{U,T})W_V(g_{V,T})
                  \left(\sum_{\gamma\in T}p_B(\gamma)^2\right)^{1/2}.
  $$
  下确界对每张给定表的所有分组与允许翻号求。可进一步对重叠检测集作非负分数覆盖，见[覆盖公式](flip.md#四个翻号的费用)。组内用混合差分后的二阶范数及 Parseval 即得。

(3) 也可只用全体 $\Omega_s$ 上的正量来读。取 $P_B=e^{R_B}$，把它正交投影到 $A$ 所有可见符号，再投到所用奇部，条件二范数平方恰为 $\sum_{\Omega_s}p_B^2$。等价地，在给定表上独立均匀抽两个解，令二者的小端符号相同，对两份 $P_B$ 的所用奇部取乘积平均。若只保留 $D_s$，再扣去已由 (1) 处理的其余 Fourier 投影即可。

这些条件没有从单纯的符号关系推出。全体 $\Omega_s$ 上的平方和由 $\overline E e^{2R_B}\le C$ 先验有界，仍须获得空间衰减。与同时翻两端相比，这里不必逐个分离大端的四个本点符号。那些符号在每个格点有一条线性关系，确实不能逐枚单独翻动。
