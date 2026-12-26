# 完整真内球与整圈带噪曲面的双向相对熵

**研究推导，待复核。** 取[四步可积](fourth.md)的三维最近邻自由 XY 非高斯伸缩协变磁极限，二点纯幂无接触，$1<q=2\Delta<2$。设观测测度 $\mu$ 紧支、$\mu(B(x,r))\le K_* r^d$，$d>4q/3$。在其上读双分量磁场乘 $\sqrt t$ 加独立标准白噪声，记作 $Y_t$。$X$ 为固定闭凸集 $E$ 内的全部真实磁记录，或它的任意独立随机后处理。假定 $\operatorname{dist}(E,\operatorname{supp}\mu)>0$。取 $\Gamma_t$ 为报告的匹配高斯，$\lambda$ 为 $X$ 的真边缘。则
$$
 \boxed{\quad
     D(\mathcal L(X,Y_t)\Vert\lambda\otimes\Gamma_t)
        +D(\lambda\otimes\Gamma_t\Vert\mathcal L(X,Y_t))\le C_T
                        \qquad(0\le t\le T).
              \quad}                                                \tag{1}
$$
尤其两律等价且真实互信息有限。$C_T$ 可依赖固定几何、上质量界和场。$1<q<3/2$ 时允许整张球面包围真内球，或对整层一侧的完整历史读取另一侧的平面片。无需柱曲率、全格距、原格单层收敛或连续磁场分隔。因表面报告相对纯噪声可[互相奇异](dichotomy.md)，此处使用**匹配二点**的高斯参考。

## 与全部已知资料可由一张平面隔开时

先在有限格胞表上，沿用[四步的符号](fourth.md#四步行和)，$U$ 为无噪声格胞磁信号，$G$ 为单色协方差。设全部已知资料 $Z$ 取自一张平面一侧的真实磁场及独立噪声，所读格胞在另一侧，二者与平面的距离至少 $0<\delta\le1$。取 $U'$ 为给定 $Z$ 后的独立条件副本。由[反射 Cauchy](white.md#一侧的任意剂量)，
$$
                  E e^{t U\cdot U'}\le E e^{t U\cdot\theta U}.
$$
具体在两边展开幂级数，左边逐项是条件磁矩的二阶平方和，右边是镜像反射平方和。有限表所需的平方指数矩由[正窗增压](frost.md)给出。

右侧满足
$$
         \log E e^{t U\cdot\theta U}
                       \le t^2\operatorname{Tr}G^2+C_T \delta^{-q}.
                                                                    \tag{2}
$$
沿用[降低重叠、升高正窗](fourth.md#降低重叠强度同时升高一枚正磁窗)，把两份场改为一份场中的原窗与镜像窗，$C_0$ 改为
$$
     \begin{pmatrix}G&R\\ R&G\end{pmatrix},\qquad
                        0\le R\le G,\qquad R\le C\delta^{-q} v v^\top
$$
逐项成立，$v_i=\sqrt{\mu_i}$。前一项由反射后距离不减。四步行和及普通行和仍一致。前三个未到四步的迹中，完全不含 $R$ 的项合为 $2t\operatorname{Tr}G^2$，含 $R$ 的各项先用其一次 $C\delta^{-q}v v^\top$ 上界，其余只用行和。故该文 (4) 改为
$\partial_t F\le C_T[\delta^{-q}+(1+z)\partial_z F]$，而 $t=0$ 的正窗仍由同一上质量界控制。沿同一曲线积分得 (2)。

给定 $Z$ 使用[后验双抽样 (2)](../charge/posterior.md#一般报告)，匹配矩阵用**无条件**的 $A=tG\otimes I_2$。条件信号的非中心二阶矩平均后恰为 $A$。于是 Jensen 及 (2) 给
$$
      E D(\mathcal L(Y_t\mid Z)\Vert\Gamma_t)
             \le \log E e^{t U\cdot U'}
                     -t^2\operatorname{Tr}G^2+C\operatorname{Tr}A^4
             \le C_T\delta^{-q}.                                   \tag{3}
$$
格胞表可任意删减。这里没有要求给定资料后仍具有同样的二点或同色正关联。

## 任意精度表的一个补回估计

在一般有限维信号 $U$ 及外部资料 $X$ 上，假设无条件 $EU=0$、协方差 $A$ 满足 $\|A\|\le L$。以对角非负矩阵 $S$ 记录各坐标精度，$Y_S=\sqrt S U+N$，标准高斯 $N$ 独立。令
$$
   H(S)=E D(\mathcal L(Y_S\mid X)\Vert\mathcal N(0,I+\sqrt S A\sqrt S)),
                 \qquad H(t)=H(tI).
$$
写
$$
 e_S=E[U\mid X,Y_S]-A\sqrt S (I+\sqrt S A\sqrt S)^{-1}Y_S .
$$
按[高斯精度微分](../pressure/rotation.md)或在单坐标上附加无穷小精度的独立高斯报告，
$$
                  \partial_{S_{ii}}H(S)=\tfrac12 E|e_{S,i}|^2.       \tag{4}
$$
具体 $H(S)$ 是匹配高斯熵减去报告给定 $X$ 的条件熵，因为二阶矩平均匹配。前者的偏导为线性预测误差的一半，后者为最优预测误差的一半。后一句也由附加精度 $h$ 的条件互信息等于 $h$ 乘当前平均条件方差的一半减去余项得到。对每份条件律，余项为中心化条件信号的 $\sqrt h$ 报告对标准噪声的相对熵，除以 $h$ 趋零；有界信号由密度展开即得，一般信号按截断事件分解、用凸性及二阶矩尾，再由条件方差控制取平均。

令 $P$ 投影到一批待删坐标，$S=t(I-P)+uP$，$0\le u\le t$。则
$$
       H(t)-H(t(I-P))\le \tfrac t2(1+tL)^2 E\|P e_{tI}\|^2 .        \tag{5}
$$
确实令 $D=\sqrt{S/t}$，从 $Y_{tI}$ 按 $D$ 降级并补独立噪声得到 $Y_S$。给定 $U,Y_S$ 后 $Y_{tI}$ 的均值是
$D Y_S+(I-D^2)\sqrt t U$。将此代入 $E[e_{tI}\mid X,Y_S]$，得到
$$
        E[e_{tI}\mid X,Y_S]=(I-R_t(I-D^2))e_S,\qquad
                      R_t=t A(I+t A)^{-1}.
$$
只须对匹配高斯的线性预测用同一恒等式，或直接相乘。左乘 $P$ 后，$I-D^2=(1-u/t)P$，故只须在删坐标上求逆，代价至多 $1+tL$。条件 Jensen 和 (4) 积分给 (5)。

## 倒序半空间

将支撑限于固定有界盒，按边长 $h$ 的二进小格胞读报告。对有限表取 $H_h(t)$ 如上，$X$ 为题中资料。因 $E$ 闭凸且有正距离，可用有限个单位法向 $n_j$、实数 $b_j$ 及共同 $a>0$，使
$$
        n_j\cdot x\le b_j-3a\quad (x\in E),\qquad
              \operatorname{supp}\mu\subset
                      \bigcup_j\{x:n_j\cdot x>b_j+3a\}.
$$
由各点的分隔平面及紧性即可。把 $b_j$ 各自作 $[-a,a]$ 上均匀平移。取 $h\le\delta\le\min(1,a/4)$。删掉碰到任一平面 $\delta$ 邻域的格胞，每个坐标被删概率至多 $C\delta$。将其余格胞指派给第一个将它判在远侧的平面。按编号**倒序**读各批。读第 $j$ 批时，先前各批和 $X$ 均在该平面近侧，且有 $\delta$ 余量。故以各批匹配参考的乘积作参考，链式法则及 (3) 给总相对熵至多 $C_T\delta^{-q}$。换回保留集的联合匹配参考只会减小，因为减去的正是联合匹配高斯对各批参考乘积的相对熵。

按 (5) 和 (4) 对删表平均，得
$$
            H_h(t)\le C_T\delta^{-q}+C_T\delta H_h'(t),
                                     \qquad 0\le t\le T+1 .         \tag{6}
$$
在此 $\|A\|$ 由一次行和一致控制。并有粗界 $H_h(t)\le C_T h^{-3}$，因为给定信号后只剩噪声熵，匹配高斯熵差按坐标数控制。取 $b>3$ 固定，若 $H_h(t)$ 足够大，取 $\delta=(2C_T/H_h(t))^{1/b}$，必在所需区间内，对不够细的格胞直接用粗界。于是 $H_h'(t)\ge c_T H_h(t)^{1+1/b}$。因 $H_h$ 递增且在 $T+1$ 仍有限，积分即得 $0\le t\le T$ 上一致常数界。

最后按[匹配参考的反超收缩](fourth.md#扣去精确二次项)对每一份 $X$ 的条件律从 $T'>T$ 降级。负阶范数下界取对数后，按参考 Jensen 及 $X$ 平均，得逆向相对熵不超过高精度正向相对熵的常数倍。取递增格胞极限，两种熵都保持上界，证得 (1)。这里没有从条件熵的平均有界推出密度负矩的联合平均有界。
