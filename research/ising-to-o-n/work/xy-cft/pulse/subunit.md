# 用有限带相消控制角振幅的倒数矩

**研究推导，待复核。** 在三维临界自由 XY 的[临界壁单位](lower.md#结论)上工作，取三次底荷 $\beta$，正单位底态 $v$、保球权 $W$、时间热步 $e^{-aH}$、反演热步 $e^{-bC}$、径向能量 $D$ 及真实伸缩 $L_s$。使用[附加角参数](../fixed/test.md#条件独立的多份试验) $r\in[0,1]$，极限振幅单位记作 $t$。这里 $r$ 表参数，$s$ 表真壁半径。空间为 $L^2(q)$ 的物理荷支撑。用 $\theta$ 区分取极限的样本，$\lambda_{\theta,x}$ 是给定物理角 $x$ 后 $r$ 的律。下文明确要求真壁端点正质量及一份紧极小伸缩系。

## 结论

置
$$
          d\mu=v^2dq,\qquad
          Y_{0,\theta}=W\int_{(0,1]}r^{-1}d\lambda_{\theta,x}(r).
$$
在下一节的条件下，$\lambda_{\theta,x}(\{0\})=0$ 几乎处处。对任一 $0<p<1$，有
$$
  \boxed{\begin{aligned}
      \sup_\theta\int
           \left(\frac{W}{v r}\right)^p\,d\mu\,d\lambda_{\theta,x}
               +\sup_\theta\int
           \left(\frac{Y_{0,\theta}}v\right)^p\,d\mu &<\infty,\\
                 \sup_\theta\int r^{-p}\,d\mu\,d\lambda_{\theta,x}
                                                         &<\infty .
  \end{aligned}}                                                     \tag{1}
$$
第二项单独估计，因为给定 $x$ 后取一次平均再作低次幂时，Jensen 只给出与所求上盖相反的方向。按[无穷占据的投影](../fixed/profile.md#可能的损失仅由调和部分造成)，$Y_{\infty,\theta}$ 也满足 $Y_0$ 所得的界。常数可依赖于整个极小系；不声称在选择极小系之前已有这些矩。

## 所需的换单位数据

以下是[极小伸缩系](../fixed/station.md)中外点倒振幅端值为零的分支所用的精确数据。

* 所有样本共享固定物理场及极限底荷。样本在一份紧空间 $\mathcal X$ 中，长度单位乘二给极小同胚 $S$。极小即每个轨道稠密。仅须将以下真壁系数列取成这种系，样本本身的其它量不要求连续。
* 对每枚 $s=2^j$，$j\in\mathbb Z$，记 $F_s,G_s$ 为[内外正读数](../pairball/reverse.md)，$\mu_s$ 为两端真壁律。给一份共同的连续阈值函数 $\varphi:[0,\infty]\to[0,1]$，支在 $[0,K]$，且
  $$
                   c_j(\theta)=\lim\mu_s[\varphi(t/G_s)]\ge c>0 .
  $$
  若在所有单位统一有 $\Pr(t/G_1>K)\to0$ 的上盖，便可如此取。零分母置无穷。特别由[一次正质量到整荷 (5)–(6)](../pairball/reverse.md#传到真实平面的整荷)，这里没有零点原子。
* 对读数 $A_{\theta,j}=s^{-3}F_s\varphi(t/G_s)$，在[真格径向展开 (2)](../pairball/radial.md#结论)取半径 $Bs$，$B$ 是足够大的统一常数。置
  $$
             x_j(\theta)=\frac{(Bs)^3}{c_j(\theta)}
                                   x_{Bs}(A_{\theta,j}).
  $$
  要求每个有限 $D$ 带上的投影随 $\theta$ 连续，且 $x_j(S^k\theta)=x_{j+k}(\theta)$。这里 $x_{Bs}(A)$ 是展开系数，另有下标 $j$ 的 $x_j(\theta)$ 是已归一的系数。换单位时用同一真实正标记、阈值和壁几何，先按原物理长度读取再将单位按二倍改变，展开唯一性给此换位式。若用朝外单位 $n=2^l$ 的自由超滤空间，这些有限维极限坐标由有界列延拓，故连续。

由[子事件的底层系数 (4)–(5)](../pairball/mix.md#在任一子事件上只留同一物理荷)，$x_j(\theta)$ 都在同一荷，且
$$
                      E_3 x_j(\theta)=v,\qquad
                            \|x_j(\theta)\|_2\le C .
$$
这里 $E_3$ 是恰在径向能量三的投影。故 $Bs\le1$ 时，在距中心一的镜面取正预测，得
$$
       w_{\theta,j}=\frac{8}{c_j(\theta)}\eta_1(A_{\theta,j})
                      =8 L_2e^{-C}(Bs)^{D-3}x_j(\theta)\ge0 .
                                                                    \tag{2}
$$
按[固定镜面截幅的下界](../fixed/profile.md#将远壁测试留在源侧)，有
$$
                  \int w_{\theta,j}Y_{0,\theta}\,dq
                              \le \frac{8K}{c}\,s^{-3} .            \tag{3}
$$
确实真格面代表的一阶均值乘 $t$ 等于
$8s^{-3} c_j(\theta)^{-1}\mu_s[(t/G_s)\varphi(t/G_s)]$，按极限读取。此处不需要 $w_{\theta,j}$ 点态有下界。

## 一次有限秩消项可反复使用

给任一整数 $m\ge1$，令 $P_m$ 投到此荷的 $3\le D<3+m$。按[完整径向带有限](../copy/purity.md#结论)，这是有限维。对每个样本，写
$$
                a_j(\theta)=(B2^j)^{D-3}P_m x_j(\theta),
                              \qquad j\in\mathbb Z .
$$
在此式中即使 $B2^j>1$ 也只用有限维向量。因为 $a_j(\theta)\to v$ 当 $j\to-\infty$，这些向量张成的空间含 $v$。这里需要有限维闭性。

在全系上选到最大张成维数 $d_m$ 的一个样本，取 $d_m$ 枚指标 $j_1,\ldots,j_{d_m}$，使对应的向量线性无关。有限个向量连续，所以在一个非空开集 $O$ 上，该组 Gram 矩阵最小本征值有严格正下界。这时它们已经张满每一份样本的整个上述空间，因 $d_m$ 是最大值。故在 $O$ 上有
$$
                    v=\sum_{i=1}^{d_m} b_i a_{j_i},
                  \qquad \sum_i |b_i|\le C_m .
$$
由极小性和紧性，$\mathcal X$ 被有限多个 $S^{-k} O$ 覆盖。若 $S^k\theta\in O$，对该样本的等式利用
$$
                     a_{j_i}(S^k\theta)
                           =2^{-k(D-3)} a_{j_i+k}(\theta)
$$
并将整式乘 $2^{k(D-3)}$，左端 $v$ 不变。于是有一个共同的有限指标集 $I_m\subset\mathbb Z$，使每个样本都可用 $I_m$ 中的向量及共同有界的系数张成 $v$。

现给任意大的正整数 $n$，将这一步用于 $S^{-n}\theta$，再乘 $2^{-n(D-3)}$，得到
$$
               \sum_{j\in I_m} b_j a_{j-n}(\theta)=v,\qquad
                            \sum_{j\in I_m}|b_j|\le C_m .          \tag{4}
$$
系数可以依赖 $n,\theta$，不要求连续。取 $n$ 足够大使所有 $B2^{j-n}<1$。置 $w=\sum_{j\in I_m} b_j w_{\theta,j-n}$。由 (2)、(4) 及 $8L_2e^{-C}v=v$，有
$$
          \|w-v\|_2\le C'_m 2^{-nm},\qquad
                   \int |w|\,Y_{0,\theta}\,dq\le C'_m 2^{3n}.       \tag{5}
$$
首项只须对各 $(B2^{j-n})^{D-3}$ 的 $D\ge3+m$ 尾用谱界，第二项由 (3) 对每项先取绝对值。等式 $8L_2e^{-C}v=v$ 可用[初级热向量 (4)](../pairball/radial.md#只沿时间轴的有限变换)或单枚中心点的展开。此处并未假设同一样本内各尺度的 $x_j$ 相等。

## 同时估计两份尾部

在 $d\mu\,d\lambda_{\theta,x}$ 下令 $Z=W/(v r)$，或令 $Z=Y_{0,\theta}/v$。两种情形下都由 (5) 得
$$
   \begin{aligned}
       \Pr\{Z>K'\}
         &\le \mu\{|w|<v/2\}
                       +\frac{2}{K'}\int Z\,\frac{|w|}{v}
                                          \,d\mu\,d\lambda_{\theta,x}\\
         &\le C_m''\big(2^{-2nm}+2^{3n}/K'\big).
   \end{aligned}
$$
因为第一个事件的 $\mu$ 概率至多 $4\|w-v\|_2^2$。取 $2^n$ 与 $(K')^{1/(2m+3)}$ 同阶，增大常数处理小阈值，得到
$$
               \Pr\{Z>K'\}\le C_m (K')^{-2m/(2m+3)}
                                            \quad(K'\ge1).          \tag{6}
$$
$m$ 任意，故有 (1) 第一行。对第二行，令 $u=v/W,\ d\rho=W^2dq$，则 $d\mu=u^2d\rho$，$u$ 在 $\mu$ 下各固定正矩有限，由[正底点的高矩](../pairball/concentration.md#任意位置点的高矩)即得。固定 $p<p'<1$，对 $1/r=u Z$ 用 Hölder，给 $Z$ 取 $p'$ 次矩，$u$ 只需一个有限次矩，得到所求结论。

(6) 不给一次矩。它允许 $\int vY_{0,\theta}\,dq$ 甚至 $\int vY_{\infty,\theta}\,dq$ 为正无穷。这正是[共同截幅及可能的损失](../fixed/profile.md#可能的损失仅由调和部分造成)与本页都没有排除的部分。对于真壁倒振幅的无穷端值，所需的 $\varphi$ 不存在，亦不能引用 (1)。

## 真面上的条件终端概率比任意负幂小

固定[零端值的极小系 (1)、(4)、(6)](../fixed/station.md#结论)，取[一条实际占据区间上的后验](posterior.md#同一份有穷片上的历史)，向过去的时间用 $l\in\mathbb Q_+$。在 $H_l$ 外令 $r_l=0$。则对整个 $H_0$ 上的实际测度 $\mathsf m=t^2p$ 的极限，几乎处处有
$$
       \boxed{\qquad
          \sup_{\substack{l\in\mathbb Q\\l\ge s}} r_l
                                    =o(s^{-L})\qquad
                             \text{对于任意 }L>0 .
            \qquad}                                                 \tag{7}
$$
与[有正底矩的链 (2)](../pairball/chain.md#结论)相比，这里需要极小系和外点倒振幅端值为零，不限于有穷的正底矩。

先有 $2/3<\alpha<1$ 时
$$
       \int u^\alpha\,d\rho
         =\int_{\mathsf G}\int u^\alpha U_g u\,d\rho\,dg
         \le \int_{\mathsf G}
                    \langle u,U_g u\rangle_\rho^\alpha\,dg<\infty.
$$
其中 $\mathsf G$ 是保球群，用[群平均 (3)](orbit.md#在不变事件上计算密度)及 $U_g u\,d\rho$ 为概率。最后一个内积为 $(1-|g0|^2)^3$，故按球心积分可积。即 $W/v$ 在 $\mu$ 下的正矩可取到严格小于 $4/3$。于是对 $0<p<1$，
$$
          \sup_\theta\int vW r^{-p}\,dq\,d\lambda_{\theta,x}
               = \sup_\theta\int
              \left(\frac{W}{vr}\right)^p
              \left(\frac Wv\right)^{1-p}\,d\mu\,d\lambda_{\theta,x}
               <\infty.                                            \tag{8}
$$
确实在第一因子取 $p'/p$ 次，选 $p'$ 小于一但充分靠近一，使另一因子上所需次数 $(1-p)p'/(p'-p)$ 小于 $4/3$，用 (1) 和 Hölder。

起始片用[后验式 (6) 之后](posterior.md#一个足以排除无界时段的倒数条件)的 $\{v'\ge t/k\}$，其中 $v'$ 强表示 $v$，记限制测度为 $\mathsf m^{(k)}$。由平面分隔及[单张面的测度 (3)](posterior.md#把热步向量读成实际随机变量)，
$$
   \begin{aligned}
        \int r_l^{\,1-p}\,d\mathsf m^{(k)}
           &\le k\int (e^{-lH}v)W r^{-p}\,dq\,d\lambda_{\theta,x}\\
           &\le C_p k(1+l)^{-3}
                         \qquad\big(l=2^j-1,\ j\ge1\big).           \tag{9}
   \end{aligned}
$$
具体地，先在末面再限一个固定有穷片。把起始面指标用 $k v'/t$ 上盖，投到末面后 $v'$ 的像表示 $e^{-lH}v$，在末片除以 $t$ 即读作 $r(e^{-lH}v)/W$。末片完整测度为 $W^2/r^2$ 乘 $dq\,d\lambda_{\theta,x}$。将片递增至 $H_l$，便得首行。末行用 $e^{-lH}v=(1+l)^{-3}L_{1+l}v$ 和[真实截幅加倍 (4)](../fixed/station.md#真实截幅的加倍式)，换去 $L_{1+l}$ 时右端是另一份样本的 (8)。因此必须在 (8) 保留统一性。

最后 $r_l^{1-p}$ 仍为上鞅，因为[后验 (2)](posterior.md#同一份有穷片上的历史)成立，且该幂递增凹。固定 $L$，取 $p<1$ 使 $(L+1)(1-p)<3$。从 $l_j=2^j-1$ 起取任意晚期有理时刻的上确界，超过 $2^{-j(L+1)}$ 的测度由 (9) 和上鞅最大估计给
$$
                     C_p k\,2^{-j(3-(L+1)(1-p))}.
$$
可先在有限张时间表上估计再作可数并。此界可和，按 $k$ 穷竭起始面，再对正整数 $L$ 取交即得 (7)。该式仍允许每个固定 $r_l$ 严格为正。
